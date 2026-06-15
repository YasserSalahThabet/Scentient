"""Quiz request/response schemas — matches AI engine's QuizResponse."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


# --- Request Schemas ---

class BigFiveScores(BaseModel):
    """Big Five personality trait scores (1-10)."""
    openness: int = Field(..., ge=1, le=10, description="I enjoy exploring new ideas and experiences")
    conscientiousness: int = Field(..., ge=1, le=10, description="I like to have a plan and follow it")
    extraversion: int = Field(..., ge=1, le=10, description="I feel energized by social gatherings")
    agreeableness: int = Field(..., ge=1, le=10, description="I value harmony and try to avoid conflict")
    neuroticism: int = Field(..., ge=1, le=10, description="I tend to worry about things")


class ScentPreferenceRequest(BaseModel):
    liked_scent_families: list[str] = Field(..., description="Scent families user likes")
    disliked_scent_families: list[str] = Field(..., description="Scent families user dislikes")
    intensity_preference: str = Field(..., description="Light, Moderate, Strong, Intense")
    tradition_preference: str = Field("both", description="Western, Eastern, Both, No Preference")


class LifestyleContextRequest(BaseModel):
    age_group: str = Field(..., description="18-24, 25-34, 35-44, 45+")
    gender: Optional[str] = Field(None, description="Male, Female, Non-binary, Prefer not to say")
    primary_occasion: str = Field(..., description="Everyday, Work, Date Night, Evening Out, Special Event, Sports/Fitness, Travel, Relaxation")
    season: str = Field(..., description="Spring, Summer, Autumn, Winter, All Season")
    fragrance_experience: str = Field(..., description="Beginner, Intermediate, Expert")
    allergies: Optional[str] = Field(None, description="Any allergies or sensitivities")


class QuizSubmissionRequest(BaseModel):
    """Complete quiz submission matching the AI engine's QuizResponse schema."""
    big_five: BigFiveScores
    current_mood: str = Field(..., description="Happy, Relaxed, Energetic, Romantic, Focused, Calm, Confident, Playful, Adventurous, Mysterious, Sensual, Nostalgic")
    scent_preferences: ScentPreferenceRequest
    lifestyle: LifestyleContextRequest


# --- Response Schemas ---

class Note(BaseModel):
    """A single scent note in a blend."""
    name: str
    family: str
    proportion: float = Field(..., ge=0, le=1)
    personality_affinity: Optional[float] = Field(None, ge=0, le=1)


class NoteLayer(BaseModel):
    """A layer of notes (top, heart, or base)."""
    notes: list[Note]


class BlendRecipeResponse(BaseModel):
    """A complete blend recipe returned to the client."""
    id: str
    user_id: str
    quiz_response_id: str
    name: str
    description: Optional[str] = None
    top_notes: NoteLayer
    heart_notes: NoteLayer
    base_notes: NoteLayer
    intensity: str
    occasion: Optional[str] = None
    season: Optional[str] = None
    tradition: Optional[str] = "western"
    personality_label: Optional[str] = None
    rating: Optional[int] = None
    is_favorite: bool = False
    created_at: datetime

    model_config = {"from_attributes": True}


class QuizResponseSummary(BaseModel):
    """Summary of a quiz response (for listing)."""
    id: str
    current_mood: str
    personality_label: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class DualBlendResponse(BaseModel):
    """Response containing both Eastern and Western blends."""
    western_blend: BlendRecipeResponse
    eastern_blend: BlendRecipeResponse
    personality_label: Optional[str] = None


class QuizSubmissionResponse(BaseModel):
    """Response after submitting a quiz."""
    quiz_response: QuizResponseSummary
    blend: Optional[BlendRecipeResponse] = None
    dual_blend: Optional[DualBlendResponse] = None