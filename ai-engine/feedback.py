"""
Scentient AI Engine - Feedback Loop
====================================
Refines future blends based on user ratings.

The feedback system:
1. Takes a RatingFeedback (user rating on a blend)
2. Analyzes which notes likely contributed to positive/negative ratings
3. Adjusts the user's personality vector accordingly
4. Returns an AdjustedRecipe with the refined blend

This allows the AI to learn what the user likes over time.
"""

import math
import hashlib
from typing import List, Optional, Dict, Any, Set
from dataclasses import asdict

from models import (
    RatingFeedback, BlendRecipe, BlendLayer, NoteAllocation,
    PersonalityVector, AdjustedRecipe, QuizResponse, ScentFamily,
    NoteLayer, Intensity, ScentTradition
)
from scent_data import NOTES, get_note
from profiler import _build_constraint_mask, MOOD_EMBEDDINGS
from formulator import formulate_from_profile


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# How much a single rating adjusts the personality vector
ADJUSTMENT_LEARNING_RATE = 0.08

# Notes that were liked get their affinities boosted by this factor
LIKED_NOTE_BOOST = 0.05

# Notes that were disliked get suppressed by this factor
DISLIKED_NOTE_PENALTY = 0.10

# Rating threshold: ratings >= this are "positive"
POSITIVE_RATING_THRESHOLD = 4  # 4+ stars


# ---------------------------------------------------------------------------
# Feedback Analysis
# ---------------------------------------------------------------------------

def _analyze_rating(feedback: RatingFeedback) -> Dict[str, Any]:
    """
    Analyze a rating to extract signals about what worked and what didn't.
    """
    is_positive = feedback.rating >= POSITIVE_RATING_THRESHOLD

    analysis = {
        "is_positive": is_positive,
        "rating_strength": (feedback.rating - 1) / 4.0,  # 0.0-1.0
    }

    return analysis


def _adjust_profile(
    original_profile: PersonalityVector,
    feedback: RatingFeedback,
    blend: BlendRecipe,
    analysis: Dict[str, Any],
) -> PersonalityVector:
    """
    Adjust the personality vector based on feedback signals.

    Positive feedback: amplify dimensions that matched well.
    Negative feedback: dampen dimensions that matched poorly.
    Specific liked/disliked notes further tune the vector.
    Also adjusts tradition_bias based on liked/disliked notes' traditions.
    """
    pv = list(original_profile.values)
    lr = ADJUSTMENT_LEARNING_RATE * analysis["rating_strength"]

    # Pad to 9D if shorter (backwards compat)
    while len(pv) < 9:
        pv.append(0.5)

    if analysis["is_positive"]:
        # Positive: slightly amplify, especially on mood dimensions
        pv[5] = min(1.0, pv[5] + lr * 0.3)  # mood pleasantness
        pv[6] = min(1.0, pv[6] + lr * 0.2)  # mood arousal
    else:
        # Negative: dampen, the profile missed the mark
        pv[5] = max(0.0, pv[5] - lr * 0.5)
        pv[6] = max(0.0, pv[6] - lr * 0.3)

    # Adjust based on specific liked notes
    for note_name in feedback.liked_notes:
        note = get_note(note_name)
        if note:
            # Boost openness and extraversion affinity if they liked it
            pv[0] = min(1.0, pv[0] + LIKED_NOTE_BOOST * note["affinities"][0])
            pv[2] = min(1.0, pv[2] + LIKED_NOTE_BOOST * note["affinities"][2])
            # Shift tradition_bias toward the note's tradition
            note_trad = note.get("tradition", ScentTradition.UNIVERSAL)
            if note_trad == ScentTradition.EASTERN:
                pv[8] = min(1.0, pv[8] + 0.03)
            elif note_trad == ScentTradition.WESTERN:
                pv[8] = max(0.0, pv[8] - 0.03)

    # Adjust based on specific disliked notes
    for note_name in feedback.disliked_notes:
        note = get_note(note_name)
        if note:
            # Reduce affinity for the traits this note represents
            for i in range(5):
                pv[i] = max(0.0, pv[i] - DISLIKED_NOTE_PENALTY * note["affinities"][i] * 0.5)
            # Shift tradition_bias away from the note's tradition
            note_trad = note.get("tradition", ScentTradition.UNIVERSAL)
            if note_trad == ScentTradition.EASTERN:
                pv[8] = max(0.0, pv[8] - 0.04)
            elif note_trad == ScentTradition.WESTERN:
                pv[8] = min(1.0, pv[8] + 0.04)

    # If mood changed from before to after, adjust mood embedding
    if feedback.mood_before and feedback.mood_after and feedback.mood_before != feedback.mood_after:
        before_emb = MOOD_EMBEDDINGS.get(feedback.mood_before, (0.5, 0.5))
        after_emb = MOOD_EMBEDDINGS.get(feedback.mood_after, (0.5, 0.5))
        # Move mood toward the after-mood slightly
        pv[5] = min(1.0, max(0.0, pv[5] + (after_emb[0] - before_emb[0]) * 0.1))
        pv[6] = min(1.0, max(0.0, pv[6] + (after_emb[1] - before_emb[1]) * 0.1))

    # Clamp all values
    pv = [max(0.0, min(1.0, v)) for v in pv]

    # Update label based on adjusted traits
    bf_norm = pv[:5]
    from profiler import _archetype_label
    new_label = _archetype_label(bf_norm, pv[5], pv[8])

    return PersonalityVector(values=[round(v, 4) for v in pv], label=new_label)


def _compute_adjustment_vector(
    original: PersonalityVector,
    adjusted: PersonalityVector,
) -> List[float]:
    """Compute the delta between original and adjusted profiles."""
    return [a - b for a, b in zip(adjusted.values, original.values)]


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def process_feedback(
    feedback: RatingFeedback,
    original_profile: PersonalityVector,
    blend: BlendRecipe,
    constraints: Dict[str, Any],
    blend_count: int = 0,
) -> AdjustedRecipe:
    """
    Process user feedback and generate an adjusted recipe.

    Args:
        feedback: User's rating and note feedback.
        original_profile: The profile that generated the original blend.
        blend: The blend that was rated.
        constraints: Scent constraints (liked/disliked families, intensity).
        blend_count: How many blends this user has had.

    Returns:
        AdjustedRecipe with the improved blend and adjustment vector.
    """
    # 1. Analyze the rating
    analysis = _analyze_rating(feedback)

    # 2. Adjust the profile
    adjusted_profile = _adjust_profile(original_profile, feedback, blend, analysis)

    # 3. Compute adjustment vector
    adj_vector = _compute_adjustment_vector(original_profile, adjusted_profile)

    # 4. Generate new blend from adjusted profile
    # Use a seed based on the feedback to ensure deterministic re-generation
    feedback_seed = int(hashlib.md5(
        f"{feedback.user_id}:{feedback.blend_id}:{feedback.rating}".encode()
    ).hexdigest()[:8], 16)

    new_blend = formulate_from_profile(
        user_id=feedback.user_id,
        profile=adjusted_profile,
        constraints=constraints,
        blend_count=blend_count,
        seed_override=feedback_seed,
    )

    return AdjustedRecipe(
        original_blend_id=feedback.blend_id,
        adjusted_recipe=new_blend,
        adjustment_vector=adj_vector,
    )


def get_feedback_recommendation(
    feedback_history: List[RatingFeedback],
    current_profile: PersonalityVector,
    default_quiz: QuizResponse,
    blend_history: List[BlendRecipe],
) -> dict:
    """
    Generate a recommendation based on all feedback history.

    This looks at overall patterns: if a user consistently rates
    certain note families highly, it boosts those families.
    If they consistently dislike a family, it suppresses it.

    Args:
        feedback_history: All feedback for this user.
        current_profile: The user's current personality vector.
        default_quiz: The user's original quiz (for constraints).
        blend_history: All blends this user has received.

    Returns:
        dict with updated constraints and profile suggestions.
    """
    # Aggregate liked/disliked note families
    family_likes: Dict[ScentFamily, int] = {}
    family_dislikes: Dict[ScentFamily, int] = {}

    for fb in feedback_history:
        if fb.rating >= POSITIVE_RATING_THRESHOLD:
            for note_name in fb.liked_notes:
                note = get_note(note_name)
                if note:
                    family_likes[note["family"]] = family_likes.get(note["family"], 0) + 1
        else:
            for note_name in fb.disliked_notes:
                note = get_note(note_name)
                if note:
                    family_dislikes[note["family"]] = family_dislikes.get(note["family"], 0) + 1

    # Build recommendations
    suggested_likes = [fam for fam, count in family_likes.items() if count >= 2]
    suggested_dislikes = [fam for fam, count in family_dislikes.items() if count >= 2]

    return {
        "current_profile": current_profile,
        "suggested_new_likes": suggested_likes,
        "suggested_new_dislikes": suggested_dislikes,
        "total_feedback_count": len(feedback_history),
        "average_rating": (
            sum(fb.rating for fb in feedback_history) / len(feedback_history)
            if feedback_history else 0.0
        ),
    }


# Quick self-test
if __name__ == "__main__":
    from models import (
        QuizResponse, BigFiveTraits, Mood, ScentPreferences, LifestyleContext,
        Gender, Occasion, Season, Intensity, ScentFamily, RatingFeedback
    )
    from profiler import profile_user
    from formulator import formulate

    # Create a user and initial blend
    quiz = QuizResponse(
        user_id="test-feedback",
        big_five=BigFiveTraits(openness=7, conscientiousness=5,
                               extraversion=6, agreeableness=5, neuroticism=5),
        current_mood=Mood.RELAXED,
        scent_preferences=ScentPreferences(
            likes=[ScentFamily.CITRUS],
            dislikes=[],
            intensity_preference=Intensity.MODERATE
        ),
        lifestyle=LifestyleContext(
            age_group="25-34", gender=Gender.FEMALE,
            primary_occasion=Occasion.EVERYDAY, season=Season.ALL_SEASON
        )
    )

    profile = profile_user(quiz)
    constraints = _build_constraint_mask(quiz.scent_preferences)
    blend = formulate(quiz, blend_count=0)

    print(f"Original blend: {blend.name}")
    print(f"Original profile: {profile.label}")

    # Simulate feedback — user didn't like it, didn't like a specific note
    feedback = RatingFeedback(
        user_id="test-feedback",
        blend_id=blend.blend_id,
        rating=2,
        disliked_notes=[blend.heart_notes.notes[0].name],
        mood_before=Mood.RELAXED,
        mood_after=Mood.FOCUSED,
    )

    result = process_feedback(feedback, profile, blend, constraints, blend_count=1)
    print(f"\nAdjusted blend: {result.adjusted_recipe.name}")
    print(f"Adjusted profile: {result.adjusted_recipe.personality_label}")
    print(f"Adjustment vector: {[round(v, 4) for v in result.adjustment_vector]}")
    print(f"Delta magnitude: {round(math.sqrt(sum(v*v for v in result.adjustment_vector)), 4)}")