
from sqlalchemy.orm import Session
from configs.logger import get_logger

logger = get_logger("user-service")

class UserService:
    
    def __init__(self, db:Session):
        
        self.db = db
        logger.info("User service hs initiated")