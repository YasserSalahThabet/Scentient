"""
Scentient AI Engine
===================
Personality-based custom fragrance formulation.
Supports both Eastern and Western scent traditions.

This package provides:
  1. profiling   — Map quiz responses to personality vectors
  2. formulation — Map personality vectors to fragrance blend recipes
  3. diversity   — Ensure every blend is unique
  4. feedback    — Learn from ratings to improve future blends
  5. dual-blend  — Generate both Eastern and Western blends

Quick Start
-----------
    from ai_engine import profile_user, formulate, formulate_dual
    from ai_engine.models import QuizResponse, BigFiveTraits, ...

    quiz = QuizResponse(...)
    profile = profile_user(quiz)

    # Single blend (respects tradition preference)
    blend = formulate(quiz)

    # Both traditions at once
    dual = formulate_dual(quiz)
    w_blend = dual.western_blend
    e_blend = dual.eastern_blend

API Documentation
-----------------
See each module for detailed docstrings:
    models.py     — Input/output schemas (the API contract)
    profiler.py   — profile_user(quiz) → PersonalityVector
    formulator.py — formulate(quiz) → BlendRecipe
                    formulate_dual(quiz) → DualBlendResult
    diversity.py  — check_diversity(), jaccard_similarity()
    feedback.py   — process_feedback() → AdjustedRecipe
    scent_data.py — NOTE database with personality affinities
"""

from .models import (
    # Enums
    Gender, Mood, ScentFamily, Occasion, Season, Intensity, NoteLayer,
    ScentTradition,
    # Input
    QuizResponse, BigFiveTraits, ScentPreferences, LifestyleContext,
    # Internal
    PersonalityVector, NoteAllocation, BlendLayer,
    # Output
    BlendRecipe, DualBlendResult, RatingFeedback, AdjustedRecipe,
)
from .profiler import profile_user, compute_profile_similarity
from .formulator import formulate, formulate_dual, formulate_from_profile
from .diversity import check_diversity, jaccard_similarity, compute_blend_hash, estimate_blend_space
from .feedback import process_feedback, get_feedback_recommendation

__version__ = "0.2.0"
__all__ = [
    # Enums
    "Gender", "Mood", "ScentFamily", "Occasion", "Season", "Intensity",
    "NoteLayer", "ScentTradition",
    # Input models
    "QuizResponse", "BigFiveTraits", "ScentPreferences", "LifestyleContext",
    # Internal models
    "PersonalityVector", "NoteAllocation", "BlendLayer",
    # Output models
    "BlendRecipe", "DualBlendResult", "RatingFeedback", "AdjustedRecipe",
    # Core API
    "profile_user", "formulate", "formulate_dual", "formulate_from_profile",
    "compute_profile_similarity",
    # Diversity
    "check_diversity", "jaccard_similarity", "compute_blend_hash",
    "estimate_blend_space",
    # Feedback
    "process_feedback", "get_feedback_recommendation",
]