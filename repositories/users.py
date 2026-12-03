
from sqlalchemy.orm import Session

from configs.logger import get_logger
from models.users import User

logger = get_logger("user-repository")

class UserRepository:
    
    def __init__(self, db:Session):
        
        self.db = db
        logger.info("User repository has initiated")
        
        
    def create(self, user:User) -> User:
        
        try:
            
            self.db.add(user)
            self.db.commit()
            self.db.refresh(user)
            
            return user
            
        except Exception:
            logger.exception("Error in user create")
            raise
        
        