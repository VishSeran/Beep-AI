
import jwt
import uuid
from datetime import datetime, timezone, timedelta
from configs.configs import ACCESS_TOKEN_EXPIRES_MINUTES
from configs.logger import get_logger
from configs.settings import project_settings



logger = get_logger("jwt")

jwt_token = jwt.PyJWT()

def create_access_token(user_id:uuid.UUID) -> str:
    
    try:
        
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
        
        token = jwt_token.encode(
            payload=payload,
            key= project_settings.JWT_SECRET_KEY,
            algorithm=project_settings.JWT_ALGORITHM
        )
        
        return token
        
    except Exception:
        logger.exception("Error in create access token")
        raise
    
    

        