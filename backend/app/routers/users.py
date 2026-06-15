"""User profile router — update profile, etc."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.user import UserProfileUpdate, UserProfileResponse, UserProfile
from app.dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserProfileResponse)
def get_profile(current_user: User = Depends(get_current_user)):
    """Get the current user's profile."""
    return UserProfileResponse(user=UserProfile.model_validate(current_user))


@router.patch("/me", response_model=UserProfileResponse)
def update_profile(
    update: UserProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Update the current user's profile."""
    if update.display_name is not None:
        current_user.display_name = update.display_name
    if update.gender is not None:
        current_user.gender = update.gender
    if update.age_group is not None:
        current_user.age_group = update.age_group
    
    db.commit()
    db.refresh(current_user)
    
    return UserProfileResponse(user=UserProfile.model_validate(current_user))
