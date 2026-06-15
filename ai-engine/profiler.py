"""
Scentient AI Engine - Personality Profiler
===========================================
Transforms raw quiz responses into a normalized personality vector.

The profiler maps:
  - Big Five personality traits (1-10 scale) → 0.0-1.0 normalized dimensions
  - Mood state → 2D mood embedding
  - Lifestyle context → adjustments to the vector
  - Scent preferences → constraint masks for formulation
  - Tradition preference → tradition_bias dimension (0=Western, 1=Eastern)

Output: PersonalityVector (9 dimensions) + constraint data for formulation.
The 9th dimension (tradition_bias) is backwards-compat: 8D profiles default to 0.3.
"""

import math
import hashlib
from typing import List, Tuple, Dict, Any, Set

from models import (
    QuizResponse, BigFiveTraits, ScentPreferences, Mood, ScentFamily,
    PersonalityVector, Intensity, ScentTradition
)


# ---------------------------------------------------------------------------
# Mood → 2D embedding map
# (Pleasantness, Arousal) — Russell's circumplex model of affect
# ---------------------------------------------------------------------------
MOOD_EMBEDDINGS: Dict[Mood, Tuple[float, float]] = {
    Mood.HAPPY:        (0.85, 0.60),
    Mood.RELAXED:      (0.70, 0.10),
    Mood.ENERGETIC:    (0.50, 0.90),
    Mood.ROMANTIC:     (0.75, 0.40),
    Mood.FOCUSED:      (0.30, 0.70),
    Mood.CALM:         (0.60, 0.05),
    Mood.CONFIDENT:    (0.65, 0.75),
    Mood.PLAYFUL:      (0.80, 0.80),
    Mood.ADVENTUROUS:  (0.60, 0.85),
    Mood.MYSTERIOUS:   (0.20, 0.50),
    Mood.SENSUAL:      (0.55, 0.45),
    Mood.NOSTALGIC:    (0.40, 0.20),
}

# Intensity → numeric mapping
INTENSITY_MAP: Dict[Intensity, float] = {
    Intensity.LIGHT:    0.15,
    Intensity.MODERATE: 0.50,
    Intensity.STRONG:   0.75,
    Intensity.INTENSE:  1.00,
}

# Mood → tradition bias hints (how "Eastern" a mood feels)
# Mysterious, Sensual, Nostalgic → lean Eastern
# Happy, Energetic, Playful → lean Western
MOOD_TRADITION_HINTS: Dict[Mood, float] = {
    Mood.HAPPY:        0.30,  # Western-leaning
    Mood.RELAXED:      0.45,
    Mood.ENERGETIC:    0.25,  # Western-leaning
    Mood.ROMANTIC:     0.55,  # slight Eastern
    Mood.FOCUSED:      0.40,
    Mood.CALM:         0.50,
    Mood.CONFIDENT:    0.35,
    Mood.PLAYFUL:      0.20,  # Western-leaning
    Mood.ADVENTUROUS:  0.50,
    Mood.MYSTERIOUS:   0.75,  # Eastern-leaning
    Mood.SENSUAL:      0.70,  # Eastern-leaning
    Mood.NOSTALGIC:    0.60,  # Eastern-leaning
}


def _normalise_big_five(bf: BigFiveTraits) -> List[float]:
    """
    Convert 1-10 Big Five scores to 0.0-1.0 normalized values.

    Also applies a slight non-linear transform:
    - Scores at extremes (1-3 or 8-10) are compressed slightly
      to reflect that most people aren't at the extreme end.
    """
    result = []
    for val in [bf.openness, bf.conscientiousness, bf.extraversion,
                bf.agreeableness, bf.neuroticism]:
        # Normalize to 0.0-1.0
        normalised = (val - 1.0) / 9.0
        # Apply gentle sigmoid compression for realism
        compressed = 1.0 / (1.0 + math.exp(-4.0 * (normalised - 0.5)))
        result.append(round(compressed, 4))
    return result


def _embed_mood(mood: Mood) -> List[float]:
    """Map mood to its 2D embedding vector."""
    pleasantness, arousal = MOOD_EMBEDDINGS.get(mood, (0.5, 0.5))
    return [round(pleasantness, 4), round(arousal, 4)]


def _compute_tradition_bias(
    quiz: QuizResponse,
    mood_pleasantness: float,
    openness_norm: float,
) -> float:
    """
    Compute tradition_bias (0.0 = strongly Western, 1.0 = strongly Eastern)
    from quiz responses.

    Factors considered:
    1. Explicit tradition_preference field (strongest signal)
    2. Liked/disliked scent families (e.g., liking ORIENTAL → Eastern)
    3. Mood state (some moods lean Eastern)
    4. Openness (high openness → more exploratory → slight Eastern lean)
    """
    bias = 0.5  # start neutral

    # --- Factor 1: Explicit tradition preference ---
    pref = quiz.scent_preferences.tradition_preference
    if pref == ScentTradition.WESTERN:
        bias -= 0.30
    elif pref == ScentTradition.EASTERN:
        bias += 0.30
    elif pref == ScentTradition.BOTH:
        bias += 0.05  # slightly Eastern-curious
    # NO_PREFERENCE stays neutral

    # --- Factor 2: Liked/disliked scent families ---
    # Families that are strongly Eastern
    eastern_families = {ScentFamily.ORIENTAL, ScentFamily.AMBER,
                        ScentFamily.MUSKY, ScentFamily.SPICY}
    # Families that are strongly Western
    western_families = {ScentFamily.CITRUS, ScentFamily.AQUATIC,
                        ScentFamily.GREEN, ScentFamily.HERBAL,
                        ScentFamily.GOURMAND}

    for family in quiz.scent_preferences.likes:
        if family in eastern_families:
            bias += 0.08
        elif family in western_families:
            bias -= 0.06

    for family in quiz.scent_preferences.dislikes:
        if family in eastern_families:
            bias -= 0.06
        elif family in western_families:
            bias += 0.05

    # --- Factor 3: Mood tradition hint ---
    mood_hint = MOOD_TRADITION_HINTS.get(quiz.current_mood, 0.5)
    bias += (mood_hint - 0.5) * 0.10  # dampened influence

    # --- Factor 4: Openness influence ---
    # High openness → exploratory → open to Eastern scents
    bias += (openness_norm - 0.5) * 0.08

    # Clamp to [0.0, 1.0]
    return round(max(0.0, min(1.0, bias)), 4)


def _archetype_label(
    big_five: List[float],
    mood_pleasantness: float,
    tradition_bias: float = 0.5,
) -> str:
    """
    Generate a human-readable archetype label based on dominant traits
    and tradition bias.
    """
    # Dominant traits (top 2)
    trait_names = ["Open", "Conscientious", "Extraverted", "Agreeable", "Sensitive"]
    pairs = sorted(
        [(val, name) for val, name in zip(big_five, trait_names)],
        key=lambda x: -x[0]
    )
    dominant = pairs[0][1]
    secondary = pairs[1][1]

    # Mood modifier
    if mood_pleasantness > 0.7:
        mood_tag = "Radiant"
    elif mood_pleasantness > 0.4:
        mood_tag = "Composed"
    else:
        mood_tag = "Intense"

    # Tradition modifier
    if tradition_bias > 0.65:
        trad_tag = "Eastern"
    elif tradition_bias < 0.35:
        trad_tag = "Western"
    else:
        trad_tag = "Global"

    archetype_map = {
        "Open": "Visionary",
        "Conscientious": "Artisan",
        "Extraverted": "Socialite",
        "Agreeable": "Harmonist",
        "Sensitive": "Poet",
    }

    primary = archetype_map.get(dominant, "Individualist")
    secondary_arch = archetype_map.get(secondary, "")

    core = f"{mood_tag} {primary}"
    if secondary_arch and secondary_arch != primary:
        core = f"{core} / {secondary_arch}"

    return f"{trad_tag} {core}"


def _build_constraint_mask(prefs: ScentPreferences) -> Dict[str, Any]:
    """
    Build constraint masks for the formulator.

    Returns:
        - liked_families: set of ScentFamily to prefer
        - disliked_families: set of ScentFamily to avoid
        - intensity_target: float 0.0-1.0
    """
    return {
        "liked_families": set(prefs.likes),
        "disliked_families": set(prefs.dislikes),
        "intensity_target": INTENSITY_MAP.get(
            prefs.intensity_preference, 0.5
        ),
    }


def _normalise_age_group(age_group: str) -> float:
    """Map age group to a sophistication factor (0.0-1.0)."""
    mapping = {
        "18-24": 0.3,
        "25-34": 0.5,
        "35-44": 0.7,
        "45+":   0.9,
    }
    return mapping.get(age_group, 0.5)


def profile_user(quiz: QuizResponse) -> PersonalityVector:
    """
    Main entry point: profile a user from their quiz responses.

    Args:
        quiz: Complete QuizResponse from the mobile app.

    Returns:
        PersonalityVector with 9 dimensions and an archetype label.
    """
    # 1. Big Five → dimensions 0-4
    bf_norm = _normalise_big_five(quiz.big_five)

    # 2. Mood → dimensions 5-6 (pleasantness, arousal)
    mood_emb = _embed_mood(quiz.current_mood)

    # 3. Lifestyle adjustments
    age_factor = _normalise_age_group(quiz.lifestyle.age_group)

    # Openness gets a small boost from age sophistication
    bf_norm[0] = min(1.0, bf_norm[0] + 0.05 * age_factor)

    # Conscientiousness is slightly higher for experienced users
    if quiz.lifestyle.fragrance_experience == "expert":
        bf_norm[1] = min(1.0, bf_norm[1] + 0.1)

    # 4. Intensity desired → dimension 7
    intensity = INTENSITY_MAP.get(
        quiz.scent_preferences.intensity_preference, 0.5
    )

    # 5. Tradition bias → dimension 8 (NEW)
    tradition_bias = _compute_tradition_bias(
        quiz, mood_emb[0], bf_norm[0]
    )

    # Assemble the 9D vector
    vector = bf_norm + mood_emb + [intensity, tradition_bias]

    # 6. Archetype label (now tradition-aware)
    label = _archetype_label(bf_norm, mood_emb[0], tradition_bias)

    return PersonalityVector(
        values=[round(v, 4) for v in vector],
        label=label
    )


def compute_profile_similarity(p1: PersonalityVector,
                                p2: PersonalityVector) -> float:
    """
    Compute cosine similarity between two personality vectors.
    Returns 0.0-1.0 where 1.0 = identical.
    Handles vectors of different lengths (auto-pads to longer length).
    """
    v1, v2 = p1.values, p2.values
    # Pad shorter vector with zeros for fair comparison
    max_len = max(len(v1), len(v2))
    v1 = v1 + [0.0] * (max_len - len(v1))
    v2 = v2 + [0.0] * (max_len - len(v2))
    dot = sum(a * b for a, b in zip(v1, v2))
    norm1 = math.sqrt(sum(a * a for a in v1))
    norm2 = math.sqrt(sum(b * b for b in v2))
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return round(dot / (norm1 * norm2), 4)


def generate_user_hash(user_id: str, profile: PersonalityVector) -> str:
    """Create a deterministic hash of a user's profile for dedup."""
    raw = f"{user_id}:{profile.values}"
    return hashlib.sha256(raw.encode()).hexdigest()[:16]


# Quick self-test
if __name__ == "__main__":
    from models import BigFiveTraits, ScentPreferences, LifestyleContext, Gender, Occasion, Season

    sample_quiz = QuizResponse(
        user_id="test-user-1",
        big_five=BigFiveTraits(
            openness=8, conscientiousness=6,
            extraversion=7, agreeableness=5, neuroticism=4
        ),
        current_mood=Mood.HAPPY,
        scent_preferences=ScentPreferences(
            likes=[ScentFamily.CITRUS, ScentFamily.FLORAL],
            dislikes=[ScentFamily.MUSKY],
            intensity_preference=Intensity.MODERATE,
            tradition_preference=ScentTradition.WESTERN,
        ),
        lifestyle=LifestyleContext(
            age_group="25-34",
            gender=Gender.FEMALE,
            primary_occasion=Occasion.EVERYDAY,
            season=Season.ALL_SEASON
        )
    )

    profile = profile_user(sample_quiz)
    print(f"Profile: {profile}")
    print(f"Archetype: {profile.label}")
    print(f"Vector: {profile.values}")
    print(f"Vector length: {len(profile.values)}")
    print(f"Tradition bias: {profile.get_tradition_bias()}")