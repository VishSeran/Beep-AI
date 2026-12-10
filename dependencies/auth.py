import uuid

from fastapi import Depends, HTTPException, Request
from sqlalchemy.orm import Session

from configs.logger import get_logger
from database.session import get_db
from exceptions.users import UserNotFoundError
from security.jwt import validate_access_token
from services.user_service import UserService

logger = get_logger("auth-dependency")

def get_current_user(request:Request, db:Session = Depends(get_db)):
    
    access_token = request.cookies.get("access_token")
    
    if not access_token:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated"
        )
        
    logger.info("access token fetched")
    
    try:
        
        payload = validate_access_token(access_token)
        
    except ValueError:
        raise HTTPException(
            status_code=401,
            detail="Invalid access token"
        )
        
    
    user_id_str = payload.get("sub")
    
    if not user_id_str:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )
        
    user_id = uuid.UUID(user_id_str)
    logger.info("user id fetched")
    
    
    user_service = UserService(db)
        
    current_user = user_service.get_user_by_id(user_id)
    
    if not current_user:
        raise UserNotFoundError("User not found")
    
    logger.info("Current user has fetched")
    return current_user
    