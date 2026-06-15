"""User authentication and profile schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr


# --- Auth ---

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenRefreshRequest(BaseModel):
    refresh_token: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class SignupRequest(BaseModel):
    email: EmailStr
    password: str
    display_name: Optional[str] = None
    age_group: Optional[str] = None  # 18-24, 25-34, 35-44, 45+
    gender: Optional[str] = None  # Male, Female, Non-binary, Prefer not to say


# --- Profile ---

class UserProfile(BaseModel):
    id: str
    email: str
    display_name: Optional[str] = None
    gender: Optional[str] = None
    age_group: Optional[str] = None
    is_premium: bool = False
    created_at: datetime

    model_config = {"from_attributes": True}


class UserProfileUpdate(BaseModel):
    display_name: Optional[str] = None
    gender: Optional[str] = None
    age_group: Optional[str] = None


class UserProfileResponse(BaseModel):
    user: UserProfile


class UserPublicProfile(BaseModel):
    id: str
    display_name: Optional[str] = None

    model_config = {"from_attributes": True}