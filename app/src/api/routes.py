from fastapi import APIRouter, HTTPException, status
from typing import List
from datetime import datetime
from .models import UserCreate, UserResponse, MessageResponse

# Create router
router = APIRouter(
    tags=["users"],
    responses={404: {"description": "Not found"}},
)

# In-memory storage for demo purposes
users_db: List[dict] = []
next_user_id = 1

@router.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    """
    Create a new user
    
    This endpoint accepts user data and creates a new user record.
    """
    global next_user_id
    
    # Check if email already exists
    for existing_user in users_db:
        if existing_user["email"] == user.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
    
    # Create new user
    new_user = {
        "id": next_user_id,
        "name": user.name,
        "email": user.email,
        "age": user.age,
        "created_at": datetime.now()
    }
    
    users_db.append(new_user)
    next_user_id += 1
    
    return UserResponse(**new_user)

@router.get("/users", response_model=List[UserResponse])
async def get_users():
    """
    Get all users
    
    Returns a list of all users in the system.
    """
    return [UserResponse(**user) for user in users_db]

@router.get("/users/{user_id}", response_model=UserResponse)
async def get_user(user_id: int):
    """
    Get a specific user by ID
    
    Returns user details for the specified user ID.
    """
    for user in users_db:
        if user["id"] == user_id:
            return UserResponse(**user)
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )

@router.delete("/users/{user_id}", response_model=MessageResponse)
async def delete_user(user_id: int):
    """
    Delete a user by ID
    
    Removes the specified user from the system.
    """
    global users_db
    
    for i, user in enumerate(users_db):
        if user["id"] == user_id:
            users_db.pop(i)
            return MessageResponse(message=f"User {user_id} deleted successfully")
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="User not found"
    )
