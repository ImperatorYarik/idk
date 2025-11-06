from pydantic import BaseModel, Field

class MessageInput(BaseModel):
    """Model for message input"""
    user_name: str = Field(..., min_length=1, max_length=100, description="User's name")
    message: str = Field(..., min_length=1, description="The message content")

class MessageResponse(BaseModel):
    """Model for message response"""
    user_name: str = Field(..., description="User's name")
    message: str = Field(..., description="The message content")
