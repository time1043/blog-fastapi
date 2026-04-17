from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


# ========================
# User Schemas
# ========================


class UserBase(BaseModel):
    username: str
    email: EmailStr  # 👈 Better than plain 'str' — validates email format


class UserCreate(UserBase):
    password: str


class User(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True  # Allows ORM object → Pydantic model conversion


# ========================
# Token Schemas
# ========================


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"  # Default to JWT standard


class TokenData(BaseModel):
    username: Optional[str] = None


# ========================
# Post Schemas
# ========================


class PostBase(BaseModel):
    content: str


class PostCreate(PostBase):
    pass  # No extra fields needed for creation


class Post(PostBase):
    id: int
    timestamp: datetime
    owner_id: int

    class Config:
        from_attributes = True


class PostWithCounts(Post):
    likes_count: int
    retweets_count: int
    owner_username: str  # Denormalized for API response convenience


class PostUpdate(BaseModel):
    content: str

    class Config:
        from_attributes = True


# ========================
# Like Schemas (if needed)
# ========================


class Like(BaseModel):
    user_id: int
    post_id: int

    class Config:
        from_attributes = True


# ========================
# Retweet Schemas (if needed)
# ========================


class Retweet(BaseModel):
    user_id: int
    post_id: int
    timestamp: datetime

    class Config:
        from_attributes = True
