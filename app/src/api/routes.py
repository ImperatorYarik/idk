from fastapi import APIRouter, status
from .models import MessageInput, MessageResponse

# Create router
router = APIRouter(
    tags=["message"],
    responses={404: {"description": "Not found"}},
)

@router.post("/message", response_model=MessageResponse, status_code=status.HTTP_200_OK)
async def post_message(message_input: MessageInput):
    """
    Post a message
    
    This endpoint accepts a user name and message, then returns the message.
    """
    return MessageResponse(
        user_name=message_input.user_name,
        message=message_input.message
    )
