from fastapi import APIRouter
from sqlalchemy.orm import Session

from configs.logger import get_logger
from services.user_service import UserService

logger = get_logger("user-route")


user_router = APIRouter(
    prefix="/user",
    tags=["user"]
)

@user_router.get("/profile")
def get_profile(
    
)
        
        