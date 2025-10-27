from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    """Model for creating a new user"""
    name: str = Field(..., min_length=1, max_length=100, description="User's name")
    email: str = Field(..., description="User's email address")
    age: Optional[int] = Field(None, ge=0, le=150, description="User's age")

class UserResponse(BaseModel):
    """Model for user response"""
    id: int = Field(..., description="User's unique ID")
    name: str = Field(..., description="User's name")
    email: str = Field(..., description="User's email address")
    age: Optional[int] = Field(None, description="User's age")
    created_at: datetime = Field(..., description="When the user was created")

class MessageResponse(BaseModel):
    """Generic message response model"""
    message: str = Field(..., description="Response message")
    success: bool = Field(default=True, description="Operation success status")
