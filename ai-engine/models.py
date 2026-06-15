"""
Scentient AI Engine - Core Data Models
========================================
Defines all input/output schemas for the personality profiling
and scent formulation pipeline.

These models serve as the contract between:
- The Mobile App (quiz input → QuizResponse)
- The Backend API (calls profile_user() → ScentProfile)
- The AI Engine (internal processing → BlendRecipe)
- The Hardware Mixer (BlendRecipe → dispense)
"""

from dataclasses import dataclass, field, asdict
from typing import List, Optional, Dict, Any
from enum import Enum
import json


# ---------------------------------------------------------------------------
# Enums – fixed vocabularies for quiz options
# ---------------------------------------------------------------------------

class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"
    NON_BINARY = "non_binary"
    PREFER_NOT_TO_SAY = "prefer_not_to_say"


class Mood(str, Enum):
    HAPPY = "happy"
    RELAXED = "relaxed"
    ENERGETIC = "energetic"
    ROMANTIC = "romantic"
    FOCUSED = "focused"
    CALM = "calm"
    CONFIDENT = "confident"
    PLAYFUL = "playful"
    ADVENTUROUS = "adventurous"
    MYSTERIOUS = "mysterious"
    SENSUAL = "sensual"
    NOSTALGIC = "nostalgic"


class ScentFamily(str, Enum):
    CITRUS = "citrus"
    FRUITY = "fruity"
    FLORAL = "floral"
    GREEN = "green"
    HERBAL = "herbal"
    SPICY = "spicy"
    WOODY = "woody"
    MUSKY = "musky"
    AMBER = "amber"
    ORIENTAL = "oriental"
    GOURMAND = "gourmand"
    AQUATIC = "aquatic"
    EARTHY = "earthy"


class Occasion(str, Enum):
    EVERYDAY = "everyday"
    WORK = "work"
    DATE_NIGHT = "date_night"
    EVENING_OUT = "evening_out"
    SPECIAL_EVENT = "special_event"
    SPORTS = "sports"
    TRAVEL = "travel"
    RELAXATION = "relaxation"


class Season(str, Enum):
    SPRING = "spring"
    SUMMER = "summer"
    AUTUMN = "autumn"
    WINTER = "winter"
    ALL_SEASON = "all_season"


class Intensity(str, Enum):
    LIGHT = "light"
    MODERATE = "moderate"
    STRONG = "strong"
    INTENSE = "intense"


class NoteLayer(str, Enum):
    TOP = "top"
    HEART = "heart"
    BASE = "base"


class ScentTradition(str, Enum):
    """
    Scent tradition / perfumery style preference.
    Western = European-style (citrus, lavender, fresh, woody, vanilla)
    Eastern = Middle Eastern / Indian / Asian-style (oud, rose, amber, saffron, musk)
    UNIVERSAL = notes that work across both traditions
    """
    WESTERN = "western"
    EASTERN = "eastern"
    UNIVERSAL = "universal"
    BOTH = "both"             # user wants both traditions
    NO_PREFERENCE = "no_preference"  # user doesn't care — engine decides


# ---------------------------------------------------------------------------
# Input schemas – what the quiz collects
# ---------------------------------------------------------------------------

@dataclass
class BigFiveTraits:
    """
    Big Five personality traits, each scored 1-10.
    1 = strongly disagree, 10 = strongly agree.

    openness:    creative, curious vs. conventional, cautious
    conscientiousness: organized, disciplined vs. spontaneous, flexible
    extraversion: outgoing, energetic vs. solitary, reserved
    agreeableness: compassionate, trusting vs. competitive, skeptical
    neuroticism:  anxious, sensitive vs. emotionally stable, confident
    """
    openness: int = 5           # 1-10
    conscientiousness: int = 5  # 1-10
    extraversion: int = 5       # 1-10
    agreeableness: int = 5      # 1-10
    neuroticism: int = 5        # 1-10

    def __post_init__(self):
        for field_name in ('openness', 'conscientiousness', 'extraversion',
                           'agreeableness', 'neuroticism'):
            val = getattr(self, field_name)
            if not (1 <= val <= 10):
                raise ValueError(
                    f"{field_name} must be between 1 and 10, got {val}"
                )


@dataclass
class ScentPreferences:
    """Which scent families the user likes, dislikes, or is neutral about."""
    likes: List[ScentFamily] = field(default_factory=list)
    dislikes: List[ScentFamily] = field(default_factory=list)
    # Intensity preference
    intensity_preference: Intensity = Intensity.MODERATE
    # Scent tradition preference (Western, Eastern, Both, or No Preference)
    tradition_preference: ScentTradition = ScentTradition.BOTH


@dataclass
class LifestyleContext:
    """
    Contextual information that influences scent selection.
    """
    age_group: str = "25-34"           # 18-24, 25-34, 35-44, 45+
    gender: Gender = Gender.PREFER_NOT_TO_SAY
    primary_occasion: Occasion = Occasion.EVERYDAY
    season: Season = Season.ALL_SEASON
    has_allergies: bool = False
    fragrance_experience: str = "beginner"  # beginner, intermediate, expert


@dataclass
class QuizResponse:
    """
    Complete input from the user quiz.
    This is the MAIN INPUT SCHEMA for the AI engine.
    """
    user_id: str
    big_five: BigFiveTraits
    current_mood: Mood
    scent_preferences: ScentPreferences
    lifestyle: LifestyleContext
    timestamp: float = 0.0  # unix epoch – set by API on receipt


# ---------------------------------------------------------------------------
# Internal representations
# ---------------------------------------------------------------------------

@dataclass
class PersonalityVector:
    """
    Normalised personality profile vector (internal representation).
    Each dimension is 0.0-1.0.

    Dimensions:
        0: openness
        1: conscientiousness
        2: extraversion
        3: agreeableness
        4: neuroticism
        5: mood_embedding (first component of mood → vector mapping)
        6: mood_embedding (second component)
        7: intensity_desired
        8: tradition_bias (0.0 = strongly Western, 1.0 = strongly Eastern)

    Note: dimension 8 (tradition_bias) is optional for backwards compat.
    Profiles with only 8 dimensions default to tradition_bias=0.3 (Western-leaning).
    """
    values: List[float] = field(default_factory=lambda: [0.5] * 9)
    label: str = ""  # human-readable archetype label

    def get_tradition_bias(self) -> float:
        """Extract tradition bias, defaulting to 0.3 if not present."""
        return self.values[8] if len(self.values) > 8 else 0.3


@dataclass
class NoteAllocation:
    """A single note in a blend layer, with proportion."""
    name: str                  # e.g. "Bergamot"
    family: ScentFamily        # e.g. ScentFamily.CITRUS
    proportion: float          # 0.0-1.0 within its layer
    personality_affinity: float = 0.5  # how well this note matches the profile


@dataclass
class BlendLayer:
    """One layer of the fragrance (top, heart, or base)."""
    notes: List[NoteAllocation] = field(default_factory=list)

    @property
    def total_proportion(self) -> float:
        return sum(n.proportion for n in self.notes)

    def normalise(self) -> None:
        """Ensure note proportions sum to 1.0."""
        total = self.total_proportion
        if total > 0:
            for n in self.notes:
                n.proportion /= total


@dataclass
class BlendRecipe:
    """
    Complete fragrance blend recipe.
    This is the MAIN OUTPUT SCHEMA for the AI engine.
    """
    user_id: str
    blend_id: str
    name: str                      # auto-generated poetic name
    description: str               # short description of the scent character
    top_notes: BlendLayer
    heart_notes: BlendLayer
    base_notes: BlendLayer
    intensity: Intensity
    occasion: Occasion
    season: Season
    tradition: ScentTradition = ScentTradition.WESTERN  # which tradition this blend belongs to
    personality_label: str = ""
    diversity_seed: int = 0

    def to_dict(self) -> Dict[str, Any]:
        """Serialise to JSON-compatible dict for the API layer."""
        return json.loads(json.dumps(asdict(self), default=str))

    def to_json(self, indent: int = 2) -> str:
        """Serialise to JSON string."""
        return json.dumps(asdict(self), default=str, indent=indent)


@dataclass
class DualBlendResult:
    """
    Result containing both an Eastern and Western blend for the same user.
    Used when the user's tradition preference is BOTH or NO_PREFERENCE.
    """
    user_id: str
    western_blend: BlendRecipe
    eastern_blend: BlendRecipe
    personality_label: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """Serialise to JSON-compatible dict for the API layer."""
        return {
            "user_id": self.user_id,
            "personality_label": self.personality_label,
            "western_blend": json.loads(json.dumps(asdict(self.western_blend), default=str)),
            "eastern_blend": json.loads(json.dumps(asdict(self.eastern_blend), default=str)),
        }

    def to_json(self, indent: int = 2) -> str:
        """Serialise to JSON string."""
        return json.dumps(self.to_dict(), indent=indent)


@dataclass
class RatingFeedback:
    """
    User rating for a blend – used by the feedback loop.
    """
    user_id: str
    blend_id: str
    rating: int       # 1-5 stars
    wore_for_hours: Optional[int] = None
    liked_notes: List[str] = field(default_factory=list)
    disliked_notes: List[str] = field(default_factory=list)
    mood_before: Optional[Mood] = None
    mood_after: Optional[Mood] = None


@dataclass
class AdjustedRecipe:
    """
    A blend adjusted based on feedback.
    Used internally by the feedback system.
    """
    original_blend_id: str
    adjusted_recipe: BlendRecipe
    adjustment_vector: List[float]  # delta applied to profile