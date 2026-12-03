
from sqlalchemy.orm import Session

from configs.logger import get_logger

logger = get_logger("user-repository")

class UserRepository:
    
    def __init__(self, db:Session):
        
        self.db = db
        logger.info("User repository has initiated")