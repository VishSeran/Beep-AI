import hashlib
import secrets
import uuid
from datetime import datetime, timedelta, timezone

import jwt
from jwt.exceptions import InvalidTokenError

from configs.configs import ACCESS_TOKEN_EXPIRES_MINUTES
from configs.logger import get_logger
from configs.settings import project_settings

logger = get_logger("jwt")

def create_access_token(user_id:uuid.UUID) -> str:
    
    if not user_id:
        raise ValueError("User ID is missing")
    
    now_time = datetime.now(timezone.utc)
    exp_time = now_time + timedelta(minutes=ACCESS_TOKEN_EXPIRES_MINUTES)
    
    payload = {
        "sub": str(user_id),
        "iat": now_time,
        "exp": exp_time,
        "type": "access"
    }
    
    token = jwt.encode(
        payload=payload,
        key= project_settings.JWT_SECRET_KEY,
        algorithm=project_settings.JWT_ALGORITHM
    )
    
    return token
    

def validate_access_token(token:str) -> dict:
        
    if not token or not token.strip():
        raise ValueError("Access token not found")
    
    payload = jwt.decode(
        token,
        project_settings.JWT_SECRET_KEY,
        project_settings.JWT_ALGORITHM
    )    
    
    if (payload.get("type") != "access"):
        raise InvalidTokenError("Invalid token type")
    
    return payload
    

def generate_refresh_token() ->str:
    
    return secrets.token_urlsafe(64)

def hash_refresh_token(token:str) -> str:
    
    return hashlib.sha256(token.encode()).hexdigest()