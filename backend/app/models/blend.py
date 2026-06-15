"""Blend recipe model — stores AI-generated fragrance blends."""

import uuid
from datetime import datetime

from sqlalchemy import Column, String, DateTime, Integer, Float, JSON, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.database import Base


class BlendRecipe(Base):
    __tablename__ = "blend_recipes"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String, ForeignKey("users.id"), nullable=False)
    quiz_response_id = Column(String, ForeignKey("quiz_responses.id"), nullable=False)
    
    # AI-generated blend data
    name = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    
    # Three-tier note structure stored as JSON
    # Format: {"notes": [{"name": "...", "family": "...", "proportion": 0.45, "personality_affinity": 0.72}]}
    top_notes = Column(JSON, nullable=False)
    heart_notes = Column(JSON, nullable=False)
    base_notes = Column(JSON, nullable=False)
    
    # Metadata
    intensity = Column(String, nullable=False)
    occasion = Column(String, nullable=True)
    season = Column(String, nullable=True)
    tradition = Column(String, nullable=False, default="western")  # western, eastern
    personality_label = Column(String, nullable=True)
    
    # User feedback (ratings)
    rating = Column(Integer, nullable=True)  # 1-5
    is_favorite = Column(Integer, default=0)  # boolean
    
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="blends")
    quiz_response = relationship("QuizResponse", back_populates="blends")