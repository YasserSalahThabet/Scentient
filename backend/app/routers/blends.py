"""Blend recipe router — browse history, rate, favorite."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field

from app.database import get_db
from app.models.user import User
from app.models.blend import BlendRecipe
from app.schemas.quiz import BlendRecipeResponse, NoteLayer, Note
from app.dependencies import get_current_user

router = APIRouter(prefix="/blends", tags=["Blends"])


class RatingRequest(BaseModel):
    rating: int = Field(..., ge=1, le=5)


class FavoriteRequest(BaseModel):
    is_favorite: bool


@router.get("/", response_model=list[BlendRecipeResponse])
def list_blends(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """List all blend recipes for the current user, newest first."""
    blends = (
        db.query(BlendRecipe)
        .filter(BlendRecipe.user_id == current_user.id)
        .order_by(BlendRecipe.created_at.desc())
        .all()
    )
    return [_blend_to_response(b) for b in blends]


@router.get("/favorites", response_model=list[BlendRecipeResponse])
def list_favorite_blends(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """List all favorited blends."""
    blends = (
        db.query(BlendRecipe)
        .filter(BlendRecipe.user_id == current_user.id, BlendRecipe.is_favorite == 1)
        .order_by(BlendRecipe.created_at.desc())
        .all()
    )
    return [_blend_to_response(b) for b in blends]


@router.get("/{blend_id}", response_model=BlendRecipeResponse)
def get_blend(
    blend_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Get a specific blend recipe."""
    blend = (
        db.query(BlendRecipe)
        .filter(BlendRecipe.id == blend_id, BlendRecipe.user_id == current_user.id)
        .first()
    )
    if not blend:
        raise HTTPException(status_code=404, detail="Blend not found")
    return _blend_to_response(blend)


@router.post("/{blend_id}/rate", response_model=BlendRecipeResponse)
def rate_blend(
    blend_id: str,
    rating_data: RatingRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Rate a blend (1-5 stars)."""
    blend = (
        db.query(BlendRecipe)
        .filter(BlendRecipe.id == blend_id, BlendRecipe.user_id == current_user.id)
        .first()
    )
    if not blend:
        raise HTTPException(status_code=404, detail="Blend not found")

    blend.rating = rating_data.rating
    db.commit()
    db.refresh(blend)
    return _blend_to_response(blend)


@router.post("/{blend_id}/favorite", response_model=BlendRecipeResponse)
def favorite_blend(
    blend_id: str,
    fav_data: FavoriteRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Toggle favorite status on a blend."""
    blend = (
        db.query(BlendRecipe)
        .filter(BlendRecipe.id == blend_id, BlendRecipe.user_id == current_user.id)
        .first()
    )
    if not blend:
        raise HTTPException(status_code=404, detail="Blend not found")

    blend.is_favorite = 1 if fav_data.is_favorite else 0
    db.commit()
    db.refresh(blend)
    return _blend_to_response(blend)


@router.delete("/{blend_id}", status_code=204)
def delete_blend(
    blend_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Delete a blend recipe."""
    blend = (
        db.query(BlendRecipe)
        .filter(BlendRecipe.id == blend_id, BlendRecipe.user_id == current_user.id)
        .first()
    )
    if not blend:
        raise HTTPException(status_code=404, detail="Blend not found")

    db.delete(blend)
    db.commit()


def _blend_to_response(blend: BlendRecipe) -> BlendRecipeResponse:
    """Convert a BlendRecipe ORM model to a response schema."""
    return BlendRecipeResponse(
        id=blend.id,
        user_id=blend.user_id,
        quiz_response_id=blend.quiz_response_id,
        name=blend.name,
        description=blend.description,
        top_notes=NoteLayer(notes=[Note(**n) for n in blend.top_notes["notes"]]),
        heart_notes=NoteLayer(notes=[Note(**n) for n in blend.heart_notes["notes"]]),
        base_notes=NoteLayer(notes=[Note(**n) for n in blend.base_notes["notes"]]),
        intensity=blend.intensity,
        occasion=blend.occasion,
        season=blend.season,
        tradition=blend.tradition,
        personality_label=blend.personality_label,
        rating=blend.rating,
        is_favorite=bool(blend.is_favorite),
        created_at=blend.created_at,
    )