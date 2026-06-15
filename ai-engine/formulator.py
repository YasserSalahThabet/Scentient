"""
Scentient AI Engine - Scent Formulation Engine
===============================================
Maps personality profiles to fragrance blend recipes,
supporting both Eastern and Western scent traditions.

The formulation algorithm:
1. Takes a PersonalityVector + constraint data (likes/dislikes)
2. Filters notes by scent tradition (Western / Eastern)
3. Scores each note by affinity match to the profile
4. Selects top-matching notes per layer (top, heart, base)
5. Assigns proportions based on affinity strength
6. Composes the final BlendRecipe with a poetic name

Notes are selected with some randomness seeded by user_id + blend count
to ensure diversity across blends for the same user.

The dual-blend API (formulate_dual) generates both a Western and an
Eastern blend for the same user in one call.
"""

import random
import math
import hashlib
from datetime import datetime, timezone
from typing import List, Dict, Any, Optional, Set, Tuple

from models import (
    PersonalityVector, QuizResponse,
    BlendRecipe, BlendLayer, NoteAllocation, DualBlendResult,
    NoteLayer, ScentFamily, Intensity, Occasion, Season,
    ScentTradition, PersonalityVector
)
from scent_data import NOTES, get_notes_by_layer_and_tradition, get_notes_by_layer
from profiler import profile_user, _build_constraint_mask


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# How many notes per layer to include
NOTES_PER_LAYER = {
    NoteLayer.TOP:  3,
    NoteLayer.HEART: 3,
    NoteLayer.BASE:  3,
}

# Proportion of each layer in the total blend (top:heart:base ratio)
LAYER_WEIGHTS = {
    NoteLayer.TOP:   0.30,   # 30% top notes — first impression
    NoteLayer.HEART: 0.40,   # 40% heart notes — core of the fragrance
    NoteLayer.BASE:  0.30,   # 30% base notes — lasting foundation
}

# How much the intensity preference influences note selection
INTENSITY_INFLUENCE = 0.3

# Diversity noise amplitude (added to affinity scores for variety)
DIVERSITY_NOISE_AMPLITUDE = 0.08

# Eastern-style naming modifiers
EASTERN_MODIFIERS = [
    "Attar", "Amber", "Noir", "Oud", "Saffron",
    "Mystique", "Sultan", "Nomad", "Caravan", "Incense",
    "Ruh", "Kashmir", "Mysore", "Rajasthan",
]

# Western-style naming modifiers
WESTERN_MODIFIERS = [
    "Lumière", "Éclat", "Brume", "Aura",
    "Ombre", "Voile", "Sillage", "Nuance",
    "Noir", "Profond", "Mystique", "Shadow",
]


# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

def _compute_note_score(
    note: Dict[str, Any],
    profile: PersonalityVector,
    liked_families: Set[ScentFamily],
    disliked_families: Set[ScentFamily],
    diversity_seed: int,
    note_index: int,
) -> float:
    """
    Compute how well a single note matches the user's personality profile.

    Factors:
    1. Big Five affinity (weighted by personality trait)
    2. Mood affinity
    3. Intensity match
    4. Family preference (liked/disliked)
    5. Tradition bias match (notes from user's preferred tradition get a boost)
    6. Small diversity noise for uniqueness
    """
    pv = profile.values
    note_aff = note["affinities"]  # [openness..neuroticism]

    # --- Big Five match (weighted by how strong that trait is in user) ---
    # A note scores well if it has high affinity for traits the user strongly expresses
    big_five_score = sum(note_aff[i] * pv[i] for i in range(5)) / 5.0

    # --- Mood match ---
    # User's mood: [pleasantness, arousal]
    # Note's mood_affinities: dict of mood -> affinity
    mood_affs = note.get("mood_affinities", {})
    # We project the user's mood onto the note's mood affinities
    # by checking how well the note matches ANY of the top mood neighbors
    # This simplified: we take the average of all mood affinities weighted
    # by how close the user's mood is to each mood's embedding
    from profiler import MOOD_EMBEDDINGS
    user_pleasantness, user_arousal = pv[5], pv[6]

    mood_score = 0.0
    for mood, aff in mood_affs.items():
        mood_emb = MOOD_EMBEDDINGS.get(mood, (0.5, 0.5))
        # Euclidean distance in mood space
        dist = math.sqrt(
            (user_pleasantness - mood_emb[0]) ** 2 +
            (user_arousal - mood_emb[1]) ** 2
        )
        # Convert distance to similarity (closer = higher)
        mood_sim = max(0, 1.0 - dist / 1.5)
        mood_score += aff * mood_sim

    mood_score = mood_score / max(len(mood_affs), 1)

    # --- Intensity match ---
    user_intensity = pv[7] if len(pv) > 7 else 0.5  # 0.0-1.0
    note_intensity = (note["intensity"] - 1.0) / 4.0  # normalize 1..5 → 0..1
    intensity_score = 1.0 - abs(user_intensity - note_intensity)
    intensity_score = intensity_score * INTENSITY_INFLUENCE

    # --- Family preference ---
    family = note["family"]
    family_boost = 0.0
    if family in liked_families:
        family_boost = 0.15
    elif family in disliked_families:
        family_boost = -0.30

    # --- Tradition bias match ---
    # If user leans Eastern, Eastern and Universal notes get a boost
    # If user leans Western, Western and Universal notes get a boost
    tradition_bias = profile.get_tradition_bias()  # 0=Western, 1=Eastern
    note_tradition = note.get("tradition", ScentTradition.UNIVERSAL)
    trad_boost = 0.0
    if tradition_bias > 0.6:
        # Eastern-leaning user
        if note_tradition == ScentTradition.EASTERN:
            trad_boost = 0.10
        elif note_tradition == ScentTradition.UNIVERSAL:
            trad_boost = 0.05
    elif tradition_bias < 0.4:
        # Western-leaning user
        if note_tradition == ScentTradition.WESTERN:
            trad_boost = 0.10
        elif note_tradition == ScentTradition.UNIVERSAL:
            trad_boost = 0.05
    # Neutral user gets no tradition boost

    # --- Diversity noise ---
    # Deterministic noise from seed + index to ensure variety
    noise_hash = hashlib.md5(
        f"{diversity_seed}:{note['name']}:{note_index}".encode()
    ).hexdigest()
    noise = (int(noise_hash[:4], 16) / 65535.0 - 0.5) * 2 * DIVERSITY_NOISE_AMPLITUDE

    total = big_five_score + mood_score + intensity_score + family_boost + trad_boost + noise
    return max(0.0, total)


def _select_notes_for_layer(
    layer: NoteLayer,
    profile: PersonalityVector,
    liked_families: Set[ScentFamily],
    disliked_families: Set[ScentFamily],
    diversity_seed: int,
    count: int,
    tradition: ScentTradition = ScentTradition.WESTERN,
) -> List[Dict[str, Any]]:
    """
    Select the best-matching notes for a given layer and tradition.
    Uses a weighted random selection from top candidates to ensure diversity.
    """
    if tradition == ScentTradition.BOTH or tradition == ScentTradition.NO_PREFERENCE:
        # Default to Western if ambiguous
        candidates = get_notes_by_layer(layer)
    else:
        candidates = get_notes_by_layer_and_tradition(layer, tradition)

    if not candidates:
        return []

    # Score each candidate
    scored = []
    for i, note in enumerate(candidates):
        score = _compute_note_score(
            note, profile, liked_families, disliked_families,
            diversity_seed, i
        )
        scored.append((score, note))

    # Sort by score descending, take top candidates for weighted selection
    scored.sort(key=lambda x: -x[0])

    # Take top 6 (or all if fewer) as candidates
    top_n = min(max(count * 2, 4), len(scored))
    candidates_pool = scored[:top_n]

    # Weighted random selection
    scores = [s for s, _ in candidates_pool]
    total_score = sum(scores)
    if total_score == 0:
        weights = [1.0 / len(candidates_pool)] * len(candidates_pool)
    else:
        weights = [s / total_score for s in scores]

    # Select without replacement
    selected = []
    pool_indices = list(range(len(candidates_pool)))
    for _ in range(min(count, len(candidates_pool))):
        if not pool_indices:
            break
        idx = random.choices(pool_indices, weights=[weights[i] for i in pool_indices], k=1)[0]
        selected.append(candidates_pool[idx][1])
        pool_indices.remove(idx)

    return selected


def _assign_proportions(notes: List[Dict[str, Any]],
                         profile: PersonalityVector,
                         liked_families: Set[ScentFamily],
                         disliked_families: Set[ScentFamily],
                         diversity_seed: int) -> BlendLayer:
    """
    Assign proportions to selected notes based on their affinity scores.
    Higher-affinity notes get larger proportions.
    """
    if not notes:
        return BlendLayer(notes=[])

    # Score each selected note for proportion weight
    weights = []
    for i, note in enumerate(notes):
        score = _compute_note_score(
            note, profile, liked_families, disliked_families,
            diversity_seed, i + 1000  # different seed offset for proportions
        )
        weights.append(max(0.01, score))

    total_weight = sum(weights)
    proportions = [w / total_weight for w in weights]

    allocations = []
    for i, note in enumerate(notes):
        allocations.append(NoteAllocation(
            name=note["name"],
            family=note["family"],
            proportion=round(proportions[i], 4),
            personality_affinity=round(weights[i], 4),
        ))

    return BlendLayer(notes=allocations)


def _generate_blend_name(
    top_notes: BlendLayer,
    heart_notes: BlendLayer,
    base_notes: BlendLayer,
    profile: PersonalityVector,
    diversity_seed: int,
    tradition: ScentTradition = ScentTradition.WESTERN,
) -> str:
    """
    Generate a poetic, unique blend name based on notes and personality.
    Uses tradition-appropriate modifiers.
    """
    top_names = [n.name for n in top_notes.notes]
    heart_names = [n.name for n in heart_notes.notes]
    base_names = [n.name for n in base_notes.notes]

    # Archetype-based prefix
    label = profile.label
    prefix = label.split("/")[0].strip() if "/" in label else label

    # Note-based suffix - pick a standout note
    all_notes = top_names + heart_names + base_names
    # Use deterministic selection from diversity_seed
    rng = random.Random(diversity_seed)
    standout = rng.choice(all_notes)

    # Choose modifiers based on tradition
    if tradition == ScentTradition.EASTERN:
        modifiers = EASTERN_MODIFIERS
    else:
        modifiers = WESTERN_MODIFIERS

    # Mood-inspired modifier selection
    pleasantness = profile.values[5]
    if pleasantness > 0.7:
        chosen = rng.choice(modifiers[:4]) if len(modifiers) >= 4 else rng.choice(modifiers)
    elif pleasantness > 0.4:
        chosen = rng.choice(modifiers[4:8]) if len(modifiers) >= 8 else rng.choice(modifiers)
    else:
        chosen = rng.choice(modifiers[8:]) if len(modifiers) >= 12 else rng.choice(modifiers)

    # Generate the name as: "Modifier Standout" or "Archetype's Standout"
    name_options = [
        f"{chosen} {standout}",
        f"{prefix}'s {standout}",
        f"{standout} {chosen}",
    ]
    return rng.choice(name_options)


def _generate_description(
    profile: PersonalityVector,
    top_notes: BlendLayer,
    heart_notes: BlendLayer,
    base_notes: BlendLayer,
    tradition: ScentTradition = ScentTradition.WESTERN,
) -> str:
    """
    Generate a poetic description of the blend's character.
    Includes tradition-appropriate language.
    """
    top_names = [n.name for n in top_notes.notes]
    heart_names = [n.name for n in heart_notes.notes]
    base_names = [n.name for n in base_notes.notes]

    pleasantness = profile.values[5]
    arousal = profile.values[6]

    # Character based on mood
    if pleasantness > 0.7 and arousal > 0.6:
        character = "bright and uplifting"
    elif pleasantness > 0.7 and arousal <= 0.6:
        character = "warm and comforting"
    elif pleasantness <= 0.7 and arousal > 0.6:
        character = "bold and captivating"
    else:
        character = "deep and intriguing"

    intensity_level = profile.values[7] if len(profile.values) > 7 else 0.5
    if intensity_level < 0.3:
        strength = "a delicate whisper of"
    elif intensity_level < 0.6:
        strength = "a balanced expression of"
    else:
        strength = "a bold statement of"

    # Tradition-specific flourish
    if tradition == ScentTradition.EASTERN:
        flourish = f"A {profile.label.lower().split('/')[0].strip()} soul wrapped in an Eastern tapestry of scent."
    else:
        flourish = f"Crafted for the {profile.label.lower().split('/')[0].strip()} spirit."

    return (
        f"{strength.capitalize()} {character} fragrance. "
        f"Opens with {', '.join(top_names)}, "
        f"unfolds into a heart of {', '.join(heart_names)}, "
        f"and settles on a base of {', '.join(base_names)}. "
        f"{flourish}"
    )


def _map_occasion(quiz: QuizResponse) -> Occasion:
    """Map the user's primary occasion or choose based on profile."""
    return quiz.lifestyle.primary_occasion


def _map_season(quiz: QuizResponse) -> Season:
    """Map season from quiz."""
    return quiz.lifestyle.season


def _map_intensity(quiz: QuizResponse) -> Intensity:
    """Map intensity preference."""
    return quiz.scent_preferences.intensity_preference


def _resolve_tradition_from_preference(
    quiz: QuizResponse,
) -> Tuple[ScentTradition, bool]:
    """
    Resolve the user's tradition preference.

    Returns:
        (chosen_tradition, wants_dual) — if wants_dual is True, the caller
        should generate both traditions.
    """
    pref = quiz.scent_preferences.tradition_preference
    if pref == ScentTradition.BOTH:
        # Generate both
        return ScentTradition.WESTERN, True
    elif pref == ScentTradition.NO_PREFERENCE:
        # Use personality to decide: high openness + adventurous = both, otherwise Western
        if quiz.big_five.openness >= 7:
            return ScentTradition.WESTERN, True
        return ScentTradition.WESTERN, False
    else:
        # Explicit preference
        return pref, False


# ---------------------------------------------------------------------------
# Core formulation (single tradition)
# ---------------------------------------------------------------------------

def _formulate_single(
    quiz: QuizResponse,
    profile: PersonalityVector,
    constraints: Dict[str, Any],
    blend_count: int,
    tradition: ScentTradition,
    seed_override: Optional[int] = None,
) -> BlendRecipe:
    """
    Internal: formulate a single blend for a given tradition.
    Used by both formulate() and formulate_dual().
    """
    liked = constraints.get("liked_families", set())
    disliked = constraints.get("disliked_families", set())

    # Generate diversity seed
    if seed_override is not None:
        diversity_seed = seed_override
    else:
        raw_seed = f"{quiz.user_id}:{tradition.value}:{blend_count}:{datetime.now(timezone.utc).isoformat()}"
        diversity_seed = int(hashlib.sha256(raw_seed.encode()).hexdigest()[:8], 16)

    # Seed the RNG
    random.seed(diversity_seed)

    # Select notes for each layer (filtered by tradition)
    top_selected = _select_notes_for_layer(
        NoteLayer.TOP, profile, liked, disliked,
        diversity_seed, NOTES_PER_LAYER[NoteLayer.TOP],
        tradition=tradition,
    )
    heart_selected = _select_notes_for_layer(
        NoteLayer.HEART, profile, liked, disliked,
        diversity_seed, NOTES_PER_LAYER[NoteLayer.HEART],
        tradition=tradition,
    )
    base_selected = _select_notes_for_layer(
        NoteLayer.BASE, profile, liked, disliked,
        diversity_seed, NOTES_PER_LAYER[NoteLayer.BASE],
        tradition=tradition,
    )

    # Assign proportions
    top_layer = _assign_proportions(top_selected, profile, liked, disliked, diversity_seed)
    heart_layer = _assign_proportions(heart_selected, profile, liked, disliked, diversity_seed)
    base_layer = _assign_proportions(base_selected, profile, liked, disliked, diversity_seed)

    # Normalise layers
    top_layer.normalise()
    heart_layer.normalise()
    base_layer.normalise()

    # Generate blend identity (tradition-aware)
    blend_name = _generate_blend_name(
        top_layer, heart_layer, base_layer, profile, diversity_seed,
        tradition=tradition,
    )
    description = _generate_description(
        profile, top_layer, heart_layer, base_layer,
        tradition=tradition,
    )

    # Create a unique blend ID with tradition prefix
    trad_prefix = "w" if tradition == ScentTradition.WESTERN else "e"
    blend_id = f"blend-{trad_prefix}-{quiz.user_id[:8]}-{diversity_seed % 100000:05d}"

    return BlendRecipe(
        user_id=quiz.user_id,
        blend_id=blend_id,
        name=blend_name,
        description=description,
        top_notes=top_layer,
        heart_notes=heart_layer,
        base_notes=base_layer,
        intensity=_map_intensity(quiz),
        occasion=_map_occasion(quiz),
        season=_map_season(quiz),
        tradition=tradition,
        personality_label=profile.label,
        diversity_seed=diversity_seed,
    )


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def formulate(
    quiz: QuizResponse,
    blend_count: int = 0,
    seed_override: Optional[int] = None,
) -> BlendRecipe:
    """
    Formulate a custom fragrance blend for a user.

    If the user's tradition preference is BOTH, this returns a Western blend
    (use formulate_dual() to get both).

    Args:
        quiz: Complete quiz response from the user.
        blend_count: How many blends this user has already had (for diversity).
        seed_override: Optional fixed seed (for testing).

    Returns:
        Complete BlendRecipe with all notes, proportions, and metadata.
    """
    # 1. Profile the user
    profile = profile_user(quiz)
    constraints = _build_constraint_mask(quiz.scent_preferences)

    # 2. Resolve tradition
    tradition, wants_dual = _resolve_tradition_from_preference(quiz)

    # 3. Formulate
    return _formulate_single(
        quiz=quiz,
        profile=profile,
        constraints=constraints,
        blend_count=blend_count,
        tradition=tradition,
        seed_override=seed_override,
    )


def formulate_dual(
    quiz: QuizResponse,
    blend_count: int = 0,
    seed_override_western: Optional[int] = None,
    seed_override_eastern: Optional[int] = None,
) -> DualBlendResult:
    """
    Formulate TWO fragrance blends for a user — one Western, one Eastern.

    This is the main entry point when the user wants to see both traditions.

    Args:
        quiz: Complete quiz response from the user.
        blend_count: How many blends this user has already had.
        seed_override_western: Optional fixed seed for Western blend.
        seed_override_eastern: Optional fixed seed for Eastern blend.

    Returns:
        DualBlendResult with both western_blend and eastern_blend.
    """
    # 1. Profile the user
    profile = profile_user(quiz)
    constraints = _build_constraint_mask(quiz.scent_preferences)

    # 2. Generate Western blend
    western_blend = _formulate_single(
        quiz=quiz,
        profile=profile,
        constraints=constraints,
        blend_count=blend_count * 2,
        tradition=ScentTradition.WESTERN,
        seed_override=seed_override_western,
    )

    # 3. Generate Eastern blend (with offset seed for diversity)
    eastern_blend = _formulate_single(
        quiz=quiz,
        profile=profile,
        constraints=constraints,
        blend_count=blend_count * 2 + 1,
        tradition=ScentTradition.EASTERN,
        seed_override=seed_override_eastern,
    )

    return DualBlendResult(
        user_id=quiz.user_id,
        western_blend=western_blend,
        eastern_blend=eastern_blend,
        personality_label=profile.label,
    )


def formulate_from_profile(
    user_id: str,
    profile: PersonalityVector,
    constraints: Dict[str, Any],
    blend_count: int = 0,
    seed_override: Optional[int] = None,
    tradition: ScentTradition = ScentTradition.WESTERN,
) -> BlendRecipe:
    """
    Formulate a blend directly from a pre-computed profile + constraints.
    Useful for the feedback loop where the profile has been adjusted.

    If tradition is WESTERN or EASTERN, uses that tradition.
    If tradition is BOTH or NO_PREFERENCE, infers from profile tradition_bias.

    Args:
        user_id: User identifier.
        profile: Pre-computed personality vector.
        constraints: Dict with 'liked_families', 'disliked_families', 'intensity_target'.
        blend_count: Blend count for diversity seeding.
        seed_override: Optional fixed seed.
        tradition: Scent tradition to use.

    Returns:
        Complete BlendRecipe.
    """
    liked = constraints.get("liked_families", set())
    disliked = constraints.get("disliked_families", set())

    # Resolve tradition from profile bias if ambiguous
    resolved_tradition = tradition
    if tradition in (ScentTradition.BOTH, ScentTradition.NO_PREFERENCE):
        trad_bias = profile.get_tradition_bias()
        resolved_tradition = (
            ScentTradition.EASTERN if trad_bias >= 0.5 else ScentTradition.WESTERN
        )

    if seed_override is not None:
        diversity_seed = seed_override
    else:
        raw_seed = f"{user_id}:fb:{resolved_tradition.value}:{blend_count}:{datetime.now(timezone.utc).isoformat()}"
        diversity_seed = int(hashlib.sha256(raw_seed.encode()).hexdigest()[:8], 16)

    random.seed(diversity_seed)

    top_selected = _select_notes_for_layer(
        NoteLayer.TOP, profile, liked, disliked,
        diversity_seed, NOTES_PER_LAYER[NoteLayer.TOP],
        tradition=resolved_tradition,
    )
    heart_selected = _select_notes_for_layer(
        NoteLayer.HEART, profile, liked, disliked,
        diversity_seed, NOTES_PER_LAYER[NoteLayer.HEART],
        tradition=resolved_tradition,
    )
    base_selected = _select_notes_for_layer(
        NoteLayer.BASE, profile, liked, disliked,
        diversity_seed, NOTES_PER_LAYER[NoteLayer.BASE],
        tradition=resolved_tradition,
    )

    top_layer = _assign_proportions(top_selected, profile, liked, disliked, diversity_seed)
    heart_layer = _assign_proportions(heart_selected, profile, liked, disliked, diversity_seed)
    base_layer = _assign_proportions(base_selected, profile, liked, disliked, diversity_seed)
    top_layer.normalise()
    heart_layer.normalise()
    base_layer.normalise()

    blend_name = _generate_blend_name(
        top_layer, heart_layer, base_layer, profile, diversity_seed,
        tradition=resolved_tradition,
    )
    description = _generate_description(
        profile, top_layer, heart_layer, base_layer,
        tradition=resolved_tradition,
    )

    trad_prefix = "w" if resolved_tradition == ScentTradition.WESTERN else "e"
    blend_id = f"blend-{trad_prefix}-{user_id[:8]}-{diversity_seed % 100000:05d}"

    # Estimate intensity from profile
    intensity_val = profile.values[7] if len(profile.values) > 7 else 0.5
    if intensity_val < 0.25:
        intensity = Intensity.LIGHT
    elif intensity_val < 0.5:
        intensity = Intensity.MODERATE
    elif intensity_val < 0.8:
        intensity = Intensity.STRONG
    else:
        intensity = Intensity.INTENSE

    return BlendRecipe(
        user_id=user_id,
        blend_id=blend_id,
        name=blend_name,
        description=description,
        top_notes=top_layer,
        heart_notes=heart_layer,
        base_notes=base_layer,
        intensity=intensity,
        occasion=Occasion.EVERYDAY,
        season=Season.ALL_SEASON,
        tradition=resolved_tradition,
        personality_label=profile.label,
        diversity_seed=diversity_seed,
    )


# Quick self-test
if __name__ == "__main__":
    from models import (
        BigFiveTraits, ScentPreferences, LifestyleContext,
        Gender, Occasion, Season, QuizResponse, Mood, Intensity, ScentFamily
    )

    # Test user 1
    quiz1 = QuizResponse(
        user_id="test-user-1",
        big_five=BigFiveTraits(openness=8, conscientiousness=6,
                               extraversion=7, agreeableness=5, neuroticism=4),
        current_mood=Mood.HAPPY,
        scent_preferences=ScentPreferences(
            likes=[ScentFamily.CITRUS, ScentFamily.FLORAL],
            dislikes=[ScentFamily.MUSKY],
            intensity_preference=Intensity.MODERATE,
            tradition_preference=ScentTradition.BOTH,
        ),
        lifestyle=LifestyleContext(
            age_group="25-34", gender=Gender.FEMALE,
            primary_occasion=Occasion.DATE_NIGHT, season=Season.SPRING
        )
    )

    # Test single blend (defaults to Western when BOTH)
    blend1 = formulate(quiz1, blend_count=0)
    print(f"=== Single blend ===")
    print(f"Name: {blend1.name}")
    print(f"Tradition: {blend1.tradition.value}")
    print(f"Description: {blend1.description[:80]}...")
    print()

    # Test dual blend
    print(f"=== Dual blend ===")
    dual = formulate_dual(quiz1, blend_count=0)
    print(f"\n--- Western ---")
    print(f"  Name: {dual.western_blend.name}")
    print(f"  Top: {[(n.name, round(n.proportion,3)) for n in dual.western_blend.top_notes.notes]}")
    print(f"  Heart: {[(n.name, round(n.proportion,3)) for n in dual.western_blend.heart_notes.notes]}")
    print(f"  Base: {[(n.name, round(n.proportion,3)) for n in dual.western_blend.base_notes.notes]}")
    print(f"\n--- Eastern ---")
    print(f"  Name: {dual.eastern_blend.name}")
    print(f"  Top: {[(n.name, round(n.proportion,3)) for n in dual.eastern_blend.top_notes.notes]}")
    print(f"  Heart: {[(n.name, round(n.proportion,3)) for n in dual.eastern_blend.heart_notes.notes]}")
    print(f"  Base: {[(n.name, round(n.proportion,3)) for n in dual.eastern_blend.base_notes.notes]}")

    # Verify they use different traditions
    from scent_data import get_note
    w_top_ok = all(
        get_note(n.name)["tradition"] in (ScentTradition.WESTERN, ScentTradition.UNIVERSAL)
        for n in dual.western_blend.top_notes.notes
    )
    e_top_ok = all(
        get_note(n.name)["tradition"] in (ScentTradition.EASTERN, ScentTradition.UNIVERSAL)
        for n in dual.eastern_blend.top_notes.notes
    )
    print(f"\nWestern uses Western/Universal notes? {'Yes' if w_top_ok else 'Check...'}")
    print(f"Eastern uses Eastern/Universal notes? {'Yes' if e_top_ok else 'Check...'}")

    # JSON output test
    json_out = dual.to_json()
    print(f"\nDual JSON output: {len(json_out)} chars")
    print(f"  Has western: {'western_blend' in json_out}")
    print(f"  Has eastern: {'eastern_blend' in json_out}")