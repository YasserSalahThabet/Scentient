"""
Scentient AI Engine — Quiz Schema Documentation
=================================================
Defines the full input schema that the mobile app quiz must provide.

This document serves as the API contract between:
  - Mobile App (what questions to ask)
  - Backend API (what data to pass to the AI engine)
  - AI Engine (what data it expects)

Every field in QuizResponse must be populated for formulate() to work.
"""

# ===========================================================================
# QUIZ QUESTIONS & INPUT SCHEMA
# ===========================================================================
#
# The quiz has five sections. All fields are required unless marked optional.
#
# --- Section 1: Big Five Personality ---
# Five questions, each answered on a 1-10 scale.
# Display as a slider with labels at each end.
#
#  Q1: "I enjoy exploring new ideas and experiences."
#      1 = "Prefer routine"       10 = "Love novelty"
#      → openness
#
#  Q2: "I like to have a plan and follow it."
#      1 = "Go with the flow"     10 = "Meticulously planned"
#      → conscientiousness
#
#  Q3: "I feel energized by social gatherings."
#      1 = "Prefer solitude"      10 = "Thrive in crowds"
#      → extraversion
#
#  Q4: "I value harmony and try to avoid conflict."
#      1 = "Speak my mind"        10 = "Keep the peace"
#      → agreeableness
#
#  Q5: "I tend to worry about things."
#      1 = "Easy-going"           10 = "Deeply sensitive"
#      → neuroticism
#
# --- Section 2: Current Mood ---
# Single-select from 12 options:
#    Happy, Relaxed, Energetic, Romantic, Focused, Calm,
#    Confident, Playful, Adventurous, Mysterious, Sensual, Nostalgic
#
# --- Section 3: Scent Preferences ---
#  Q6: "Which scent families do you love?"  (multi-select)
#      Options: citrus, fruity, floral, green, herbal, spicy,
#               woody, musky, amber, oriental, gourmand, aquatic, earthy
#
#      → Used to gauge tradition_bias: liking ORIENTAL, AMBER, MUSKY, SPICY
#        suggests Eastern lean; liking CITRUS, AQUATIC, GREEN suggests Western lean.
#
#  Q7: "Which scent families do you dislike?"  (multi-select)
#      Same options as Q6.
#
#  Q8: "How strong do you like your fragrance?"
#      Light | Moderate | Strong | Intense
#
#  Q9: "What scent tradition appeals to you most?"
#      Western (European-style — citrus, lavender, fresh, woody, vanilla)
#      Eastern (Middle Eastern / Asian-style — oud, rose, amber, saffron, musk)
#      Both (I want to see both traditions!)
#      No Preference (surprise me!)
#
#      → This is the strongest signal for tradition_bias in the profile.
#      → If "Both" is selected, the API returns a DualBlendResult
#        containing two full blend recipes (western + eastern).
#      → If "No Preference", the engine infers bias from other quiz answers.
#
#  Q9b (tradition gauge — helps refine tradition_bias):
#      "Do you lean toward warm, resinous scents or fresh, citrusy ones?"
#      1 = "Definitely fresh & citrusy"   → Western lean
#      5 = "Balanced / both"              → Neutral
#      10 = "Definitely warm & resinous"  → Eastern lean
#
#  Q9c (tradition gauge — mood association):
#      "Which atmosphere do you find more alluring?"
#      A) A misty Mediterranean citrus grove at dawn  → Western
#      B) A bustling Middle Eastern spice market at dusk  → Eastern
#      C) Both sound wonderful  → Neutral/Curious
#      D) Neither particularly  → No strong preference
#
#      → These gauge questions give the profiler subtle signals to
#        compute a nuanced tradition_bias even when the user selects
#        "No Preference" or "Both" in Q9.
#
# --- Section 4: Lifestyle Context ---
#  Q10: "What's your age group?"
#       18-24 | 25-34 | 35-44 | 45+
#
#  Q11: "What's your primary use for this fragrance?"
#       Everyday | Work | Date Night | Evening Out | Special Event |
#       Sports/Fitness | Travel | Relaxation
#
#  Q12: "What season will you wear this in?"
#       Spring | Summer | Autumn | Winter | All Season
#
#  Q13: "How experienced are you with fragrances?"
#       Beginner (new to fragrances) |
#       Intermediate (know what I like) |
#       Expert (connoisseur)
#
#  Q14: "Any allergies or sensitivities?" (optional)
#       Free text field. If filled, certain strong notes may be avoided.
#
# --- Section 5: Account Info (collected at sign-up) ---
#  Gender identity (optional): Male | Female | Non-binary | Prefer not to say


# ===========================================================================
# INPUT SCHEMA (Python representation)
# ===========================================================================
#
# from ai_engine.models import (
#     QuizResponse, BigFiveTraits, ScentPreferences, LifestyleContext,
#     Mood, ScentFamily, Intensity, Occasion, Season, Gender, ScentTradition
# )
#
# quiz = QuizResponse(
#     user_id="user-uuid-here",
#     big_five=BigFiveTraits(
#         openness=8,              # 1-10
#         conscientiousness=6,     # 1-10
#         extraversion=7,          # 1-10
#         agreeableness=5,         # 1-10
#         neuroticism=4,           # 1-10
#     ),
#     current_mood=Mood.HAPPY,
#     scent_preferences=ScentPreferences(
#         likes=[ScentFamily.CITRUS, ScentFamily.FLORAL],
#         dislikes=[ScentFamily.MUSKY],
#         intensity_preference=Intensity.MODERATE,
#         tradition_preference=ScentTradition.BOTH,  # Western, Eastern, Both, No Preference
#         # tradition_gauge_q9b=3,   # (optional) 1=fresh/citrusy → 10=warm/resinous
#         # tradition_gauge_q9c="A", # (optional) A=Mediterranean, B=Spice Market, C=Both, D=Neither
#     ),
#     lifestyle=LifestyleContext(
#         age_group="25-34",
#         gender=Gender.FEMALE,
#         primary_occasion=Occasion.DATE_NIGHT,
#         season=Season.SPRING,
#         has_allergies=False,
#         fragrance_experience="intermediate",
#     ),
# )
#
# # → Single blend (respects tradition preference)
# from ai_engine import profile_user, formulate
# profile = profile_user(quiz)       # → PersonalityVector (9D now with tradition_bias)
# blend   = formulate(quiz)          # → BlendRecipe (single tradition)
# print(profile.get_tradition_bias())  # → 0.0 (Western) to 1.0 (Eastern)
#
# # → Dual blend (get both traditions)
# from ai_engine import formulate_dual
# dual    = formulate_dual(quiz)     # → DualBlendResult
# western = dual.western_blend       # → BlendRecipe (Western tradition)
# eastern = dual.eastern_blend       # → BlendRecipe (Eastern tradition)


# ===========================================================================
# OUTPUT SCHEMA
# ===========================================================================
#
# --- Single Blend (BlendRecipe) ---
# Serialised via blend.to_dict() or blend.to_json():
#
# {
#   "user_id": "user-uuid-here",
#   "blend_id": "blend-w-user-12345",
#   "name": "Lumière Bergamot",
#   "description": "...",
#   "tradition": "western",           # NEW: "western", "eastern"
#   "top_notes": {
#     "notes": [
#       {"name": "Bergamot", "family": "citrus", "proportion": 0.45, "personality_affinity": 0.72},
#       {"name": "Grapefruit", "family": "citrus", "proportion": 0.30, ...},
#       {"name": "Pink Pepper", "family": "spicy", "proportion": 0.25, ...}
#     ]
#   },
#   "heart_notes": { ... },
#   "base_notes": { ... },
#   "intensity": "moderate",
#   "occasion": "date_night",
#   "season": "spring",
#   "personality_label": "Radiant Socialite / Harmonist"
# }
#
# --- Dual Blend (DualBlendResult) ---
# Serialised via dual.to_dict() or dual.to_json():
#
# {
#   "user_id": "user-uuid-here",
#   "personality_label": "Radiant Visionary / Socialite",
#   "western_blend": { <full BlendRecipe with tradition="western"> },
#   "eastern_blend":  { <full BlendRecipe with tradition="eastern"> }
# }


# ===========================================================================
# BACKEND API INTEGRATION
# ===========================================================================
#
# The backend API should:
# 1. Accept quiz data as JSON from the mobile app
# 2. Construct a QuizResponse object (including tradition_preference)
# 3. Call profile_user() to get the personality profile (store for reuse)
# 4. If tradition_preference is BOTH:
#      Call formulate_dual() → DualBlendResult
#      Return dual.to_dict() (contains both western_blend and eastern_blend)
#    Else:
#      Call formulate() → BlendRecipe
#      Return blend.to_dict() (single blend in the chosen tradition)
# 5. Persist the blend recipe(s) in the database
# 6. When user submits rating feedback, call process_feedback()
#
# Example endpoints:
#
#   POST /api/v1/blend/generate
#   Body: { quiz data as JSON (including tradition_preference) }
#   Response: { single blend recipe as JSON }
#
#   POST /api/v1/blend/generate-dual
#   Body: { quiz data as JSON }
#   Response: { western_blend: {...}, eastern_blend: {...} }
#
#   POST /api/v1/blend/rate
#   Body: { blend_id, rating, liked_notes, disliked_notes }
#   Response: { adjusted_recipe as JSON }