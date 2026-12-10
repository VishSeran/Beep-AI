from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from configs.logger import get_logger
from database.session import get_db
from dependencies.auth import get_current_user
from models.users import User
from schema.user import (
    GetUserResponse,
    UserDeleteResponse,
    UserNameUpdateRequest,
    UserNameUpdateResponse,
    UserPasswordUpdateRequest,
    UserPasswordUpdateResponse,
)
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
    
@user_router.post("/updatename", response_model=UserNameUpdateResponse)
def update_user_name(
    
    data:UserNameUpdateRequest,
    current_user:User = Depends(get_current_user),
    db:Session = Depends(get_db)
):
    user_service = UserService(db)
    logger.info("user service has initiated")
    
    user_id = current_user.id
    updated_user = user_service.update_username(
        data.name,
        user_id
    )
    
    return {
        
        "user_id": user_id,
        "name": updated_user.name,
        "message": "User name has updated successfully"
    }
    
    
@user_router.post("/updatepassword", response_model=UserPasswordUpdateResponse)
def update_password(
    
    data:UserPasswordUpdateRequest,
    current_user:User = Depends(get_current_user),
    db:Session = Depends(get_db)
):
    user_service = UserService(db)
    logger.info("user service has initiated")
    
    user_id = current_user.id
    user_service.update_password(
        data.password,
        user_id
    )
    
    return {
        "user_id": user_id,
        "message": "Password has updated successfully"
    }
    
@user_router.delete("/delete", response_model=UserDeleteResponse)
def delete_account(
    current_user:User = Depends(get_current_user),
    db:Session = Depends(get_db)
):
    
    user_id = current_user.id
    
    user_service = UserService(db)
    logger.info("user service has initiated")
    user_service.delete_user(user_id)
    
    return {
        
        "user_id": user_id,
        "message": "User has deleted successfully"
    }
    
    
    
    
    
        
        