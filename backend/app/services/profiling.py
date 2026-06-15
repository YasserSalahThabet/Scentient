"""AI profiling service — interface to the AI/ML engine.

Supports dual-blend generation (Eastern + Western traditions).
Falls back to realistic mock when the AI engine is not available.
"""

import logging
import sys
from typing import Optional

from app.schemas.quiz import QuizSubmissionRequest

logger = logging.getLogger(__name__)

# Try to load the real AI engine
AI_ENGINE_PATH = "/home/team/shared/ai-engine"
_engine = None
try:
    if AI_ENGINE_PATH not in sys.path:
        sys.path.insert(0, AI_ENGINE_PATH)
    import ai_engine
    _engine = ai_engine
    logger.info("✅ Real AI engine loaded successfully from %s", AI_ENGINE_PATH)
except (ImportError, ModuleNotFoundError) as e:
    logger.warning("⚠️ AI engine not available (%s), using mock fallback", e)


class ProfilingService:
    """Service that bridges the API with the AI profiling engine.

    Uses the real AI engine when available, falls back to mock for development.
    """

    def __init__(self):
        self.use_mock = _engine is None

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def profile_and_formulate(
        self, quiz_data: QuizSubmissionRequest, user_id: str
    ) -> dict:
        """Run personality profiling and scent formulation (single tradition).

        Returns a dict matching the BlendRecipe model.
        """
        if not self.use_mock:
            return self._call_engine_single(quiz_data, user_id)
        return self._mock_single(quiz_data, user_id)

    def profile_and_formulate_dual(
        self, quiz_data: QuizSubmissionRequest, user_id: str
    ) -> dict:
        """Run profiling and generate both Eastern + Western blends.

        Returns a dict with keys: user_id, personality_label,
        western_blend (dict), eastern_blend (dict).
        Each blend dict matches the BlendRecipe model.
        """
        if not self.use_mock:
            return self._call_engine_dual(quiz_data, user_id)
        return self._mock_dual(quiz_data, user_id)

    # ------------------------------------------------------------------
    # Real AI engine integration
    # ------------------------------------------------------------------

    def _build_engine_quiz(self, quiz_data: QuizSubmissionRequest, user_id: str):
        """Construct an ai_engine.models.QuizResponse from API request data."""
        from ai_engine.models import (
            BigFiveTraits, ScentPreferences, ScentFamily, Intensity,
            LifestyleContext, Mood, Gender, Occasion, Season, ScentTradition,
            QuizResponse,
        )

        big_five = BigFiveTraits(
            openness=quiz_data.big_five.openness,
            conscientiousness=quiz_data.big_five.conscientiousness,
            extraversion=quiz_data.big_five.extraversion,
            agreeableness=quiz_data.big_five.agreeableness,
            neuroticism=quiz_data.big_five.neuroticism,
        )

        # Map mood string to enum
        mood_map = {m.name.upper(): m for m in Mood}
        mood = mood_map.get(quiz_data.current_mood.upper().replace(" ", "_"), Mood.HAPPY)

        # Map scent families
        sf_map = {sf.name.upper(): sf for sf in ScentFamily}
        likes = [
            sf_map.get(f.upper()) for f in quiz_data.scent_preferences.liked_scent_families
            if sf_map.get(f.upper())
        ]
        dislikes = [
            sf_map.get(f.upper()) for f in quiz_data.scent_preferences.disliked_scent_families
            if sf_map.get(f.upper())
        ]

        # Map intensity
        intensity_map = {
            "light": Intensity.LIGHT, "moderate": Intensity.MODERATE,
            "strong": Intensity.STRONG, "intense": Intensity.INTENSE,
        }
        intensity = intensity_map.get(
            quiz_data.scent_preferences.intensity_preference.lower(), Intensity.MODERATE
        )

        # Map tradition preference
        tradition_map = {
            "western": ScentTradition.WESTERN,
            "eastern": ScentTradition.EASTERN,
            "both": ScentTradition.BOTH,
            "no_preference": ScentTradition.NO_PREFERENCE,
        }
        tradition_pref = tradition_map.get(
            quiz_data.scent_preferences.tradition_preference.lower().replace(" ", "_"),
            ScentTradition.BOTH,
        )

        scent_prefs = ScentPreferences(
            likes=likes,
            dislikes=dislikes,
            intensity_preference=intensity,
            tradition_preference=tradition_pref,
        )

        # Map lifestyle
        gender_map = {g.name.upper(): g for g in Gender}
        occasion_map = {o.name.upper(): o for o in Occasion}
        season_map = {s.name.upper(): s for s in Season}

        gender = gender_map.get(
            quiz_data.lifestyle.gender.upper() if quiz_data.lifestyle.gender else "",
            Gender.PREFER_NOT_TO_SAY,
        )
        occasion = occasion_map.get(
            quiz_data.lifestyle.primary_occasion.upper().replace(" ", "_"),
            Occasion.EVERYDAY,
        )
        season = season_map.get(
            quiz_data.lifestyle.season.upper().replace(" ", "_"),
            Season.ALL_SEASON,
        )

        lifestyle = LifestyleContext(
            age_group=quiz_data.lifestyle.age_group,
            gender=gender,
            primary_occasion=occasion,
            season=season,
            has_allergies=bool(quiz_data.lifestyle.allergies),
            fragrance_experience=quiz_data.lifestyle.fragrance_experience,
        )

        return QuizResponse(
            user_id=user_id,
            big_five=big_five,
            current_mood=mood,
            scent_preferences=scent_prefs,
            lifestyle=lifestyle,
        )

    def _call_engine_single(self, quiz_data: QuizSubmissionRequest, user_id: str) -> dict:
        """Call the real AI engine for a single tradition blend."""
        quiz = self._build_engine_quiz(quiz_data, user_id)
        profile = _engine.profile_user(quiz)
        blend = _engine.formulate(quiz)
        result = blend.to_dict()
        # Add blend_id as our DB id placeholder
        result["tradition"] = result.get("tradition", "western")
        return result

    def _call_engine_dual(self, quiz_data: QuizSubmissionRequest, user_id: str) -> dict:
        """Call the real AI engine for dual blend generation."""
        quiz = self._build_engine_quiz(quiz_data, user_id)
        dual = _engine.formulate_dual(quiz)
        result = dual.to_dict()
        return result

    # ------------------------------------------------------------------
    # Mock fallback (for development without the AI engine)
    # ------------------------------------------------------------------

    def _mock_single(self, quiz_data: QuizSubmissionRequest, user_id: str) -> dict:
        """Generate a single mock blend for development."""
        import random

        tradition = quiz_data.scent_preferences.tradition_preference.lower()
        if tradition not in ("western", "eastern"):
            tradition = random.choice(["western", "eastern"])

        result = self._mock_blend(quiz_data, user_id, tradition)
        return result

    def _mock_dual(self, quiz_data: QuizSubmissionRequest, user_id: str) -> dict:
        """Generate mock Eastern + Western blends for development."""
        western = self._mock_blend(quiz_data, user_id, "western")
        eastern = self._mock_blend(quiz_data, user_id, "eastern")

        personality_label = western.get("personality_label", "Visionary / Socialite")

        return {
            "user_id": user_id,
            "personality_label": personality_label,
            "western_blend": western,
            "eastern_blend": eastern,
        }

    def _mock_blend(
        self, quiz_data: QuizSubmissionRequest, user_id: str, tradition: str
    ) -> dict:
        """Generate a single realistic mock blend."""
        import random

        # Note pools split by tradition
        note_pools = {
            "western": {
                "citrus": ["Bergamot", "Grapefruit", "Lemon", "Orange", "Mandarin", "Lime", "Yuzu"],
                "fruity": ["Apple", "Pear", "Peach", "Raspberry", "Blackcurrant"],
                "floral": ["Rose", "Jasmine", "Lavender", "Violet", "Lily of the Valley"],
                "green": ["Green Tea", "Grass", "Fig Leaf", "Galbanum", "Vetiver"],
                "herbal": ["Rosemary", "Sage", "Thyme", "Basil", "Chamomile"],
                "spicy": ["Cinnamon", "Ginger", "Nutmeg", "Pink Pepper", "Cardamom"],
                "woody": ["Sandalwood", "Cedar", "Patchouli", "Pine", "Cypress"],
                "aquatic": ["Sea Salt", "Ozone", "Ocean Accord", "Water Lily"],
                "gourmand": ["Vanilla", "Chocolate", "Coffee", "Caramel", "Almond", "Coconut"],
                "amber": ["Amber", "Labdanum", "Benzoin", "Tolu Balsam"],
            },
            "eastern": {
                "spicy": ["Saffron", "Cardamom", "Cinnamon", "Clove", "Nutmeg", "Pink Pepper"],
                "floral": ["Rose", "Jasmine", "Ylang-Ylang", "Orange Blossom", "Neroli"],
                "woody": ["Oud", "Sandalwood", "Cedar", "Patchouli", "Agarwood"],
                "amber": ["Amber", "Vanilla", "Labdanum", "Benzoin", "Copal"],
                "oriental": ["Frankincense", "Myrrh", "Opoponax", "Peru Balsam"],
                "musky": ["Musk", "Cashmeran", "Ambroxan", "Civet"],
                "gourmand": ["Honey", "Dates", "Almond", "Sesame", "Coffee"],
                "citrus": ["Bergamot", "Lemon", "Mandarin", "Bitter Orange"],
                "earthy": ["Oakmoss", "Petrichor", "Cedarwood", "Clay"],
                "fruity": ["Blackcurrant", "Fig", "Plum", "Raspberry", "Pomegranate"],
            },
        }

        likes = quiz_data.scent_preferences.liked_scent_families
        intensity = quiz_data.scent_preferences.intensity_preference.lower()
        big5 = quiz_data.big_five

        # Personality label based on big five + tradition
        labels = []
        if big5.openness >= 7:
            labels.append("Visionary" if tradition == "western" else "Mystic")
        if big5.extraversion >= 7:
            labels.append("Socialite" if tradition == "western" else "Charismatic")
        if big5.agreeableness >= 7:
            labels.append("Harmonist" if tradition == "western" else "Diplomat")
        if big5.conscientiousness >= 7:
            labels.append("Architect" if tradition == "western" else "Sage")
        if big5.neuroticism >= 7:
            labels.append("Sensitive Soul" if tradition == "western" else "Deep Thinker")
        if not labels:
            labels.append("Authentic Spirit" if tradition == "western" else "Free Spirit")

        personality_label = " / ".join(labels[:2])

        # Select note pool based on tradition and preferences
        pool = note_pools[tradition]
        preferred_families = [f for f in likes if f in pool] if likes else list(pool.keys())

        def pick_notes(family_prefs, count=3):
            candidates = []
            for fam in family_prefs or list(pool.keys()):
                candidates.extend(pool.get(fam, pool.get(list(pool.keys())[0], ["Bergamot"])))
            random.shuffle(candidates)
            chosen = candidates[:count]
            return [
                {
                    "name": n,
                    "family": next((f for f, notes in pool.items() if n in notes), "unknown"),
                    "proportion": round(random.uniform(0.25, 0.55), 2),
                    "personality_affinity": round(random.uniform(0.65, 0.95), 2),
                }
                for n in chosen
            ]

        # Generate name
        if tradition == "western":
            prefix_pool = ["Lumière", "Noir", "Aura", "Soleil", "Velvet", "Cascade", "Ember",
                           "Mystique", "Azure", "Crystal", "Shadow", "Drift", "Bloom", "Linen"]
        else:
            prefix_pool = ["Oud", "Saffron", "Amber", "Henna", "Gold", "Ember", "Mystic",
                           "Royal", "Silk", "Spice", "Rose", "Midnight", "Crimson"]

        suffix_pool = pool.get(preferred_families[0] if preferred_families else "floral",
                               ["Sandalwood", "Rose"])
        blend_name = f"{random.choice(prefix_pool)} {random.choice(suffix_pool)}"

        top = pick_notes(preferred_families[:2] if preferred_families else ["citrus", "green"], 3)
        heart = pick_notes(preferred_families[1:3] if len(preferred_families) > 1 else ["floral", "spicy"], 3)
        base = pick_notes(preferred_families[-2:] if len(preferred_families) > 1 else ["woody", "amber", "musky"], 3)

        return {
            "name": blend_name,
            "description": f"A captivating {tradition} blend for the {personality_label.lower()}.",
            "top_notes": {"notes": top},
            "heart_notes": {"notes": heart},
            "base_notes": {"notes": base},
            "intensity": intensity,
            "occasion": quiz_data.lifestyle.primary_occasion,
            "season": quiz_data.lifestyle.season,
            "tradition": tradition,
            "personality_label": personality_label,
        }


# Singleton instance
profiling_service = ProfilingService()