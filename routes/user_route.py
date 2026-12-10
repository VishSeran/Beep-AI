from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from configs.logger import get_logger
from dependencies.auth import get_current_user
from models.users import User
from schema.user import GetUserResponse
from services.user_service import UserService

logger = get_logger("user-route")


user_router = APIRouter(
    prefix="/user",
    tags=["user"]
)

@user_router.get("/profile", response_model=GetUserResponse)
def get_profile(
    current_user:User = Depends(get_current_user)
):
    
    return {
        
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email
    }
        
        