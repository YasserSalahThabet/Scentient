"""Quiz response models — matches AI engine's QuizResponse schema."""

import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Integer, JSON, ForeignKey
from sqlalchemy.orm import relationship

from app.database import Base


class QuizResponse(Base):
    __tablename__ = "quiz_responses"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    
    # Big Five Personality scores (1-10)
    openness = Column(Integer, nullable=False)
    conscientiousness = Column(Integer, nullable=False)
    extraversion = Column(Integer, nullable=False)
    agreeableness = Column(Integer, nullable=False)
    neuroticism = Column(Integer, nullable=False)
    
    # Current mood (single select from 12 options)
    current_mood = Column(String, nullable=False)
    
    # Scent preferences (JSON arrays for likes/dislikes)
    liked_scent_families = Column(JSON, nullable=False)  # list[str]
    disliked_scent_families = Column(JSON, nullable=False)  # list[str]
    intensity_preference = Column(String, nullable=False)  # Light, Moderate, Strong, Intense
    
    # Lifestyle context
    age_group = Column(String, nullable=False)
    gender = Column(String, nullable=True)
    primary_occasion = Column(String, nullable=False)
    season = Column(String, nullable=False)
    fragrance_experience = Column(String, nullable=False)
    allergies = Column(String, nullable=True)
    
    # Personality profile result (cached from AI engine)
    personality_label = Column(String, nullable=True)
    personality_vector = Column(JSON, nullable=True)  # full vector stored as JSON
    
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="quiz_responses")
    blends = relationship("BlendRecipe", back_populates="quiz_response")
