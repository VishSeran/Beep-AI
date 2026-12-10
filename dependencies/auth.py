import uuid

from fastapi import Depends, Request, HTTPException
from sqlalchemy.orm import Session

from configs.logger import get_logger
from database.session import get_db
from security.jwt import validate_access_token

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
    