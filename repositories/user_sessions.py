from sqlalchemy.orm import Session

from configs.logger import get_logger
from models.user_sessions import UserSessions


logger = get_logger("User-session-repository")

class UserSessionsRepository:
    
    def __init__(self, db:Session):
        
        self.db = db
        logger.info("db has initialted")
        
    def create(self, session:UserSessions) -> UserSessions:
        
        try:
            
            self.db.add(session)
            self.db.commit()
            self.db.refresh(session)
            
            return session
            
        except Exception:
            logger.exception("Error in create session")
            raise