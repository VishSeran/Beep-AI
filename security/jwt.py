

import uuid
from datetime import datetime, timezone, timedelta
from configs.configs import ACCESS_TOKEN_EXPIRES_MINUTES
from configs.logger import get_logger


logger = get_logger("jwt")


def create_access_token(user_id:uuid.UUID) -> str:
    
    try:
        
        if not user_id:
            raise ValueError("User ID is missing")
        
        now_time = datetime.now(timezone.utc)
        exp_time = now_time + timedelta(minutes=ACCESS_TOKEN_EXPIRES_MINUTES)
        
        
        
        
    except Exception:
        logger.exception("Error in create access token")
        