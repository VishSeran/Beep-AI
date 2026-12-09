import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from configs.logger import get_logger
from models.user_sessions import UserSessions

logger = get_logger("User-session-repository")

class UserSessionsRepository:
    
    def __init__(self, db:Session):
        
        self.db = db
        logger.info("db has initialted")
        
    def create(self, session:UserSessions) -> UserSessions:
        
        self.db.add(session)
        self.db.flush()
        
        return session
    
    def get_session(self, user_id:uuid.UUID, hash_token:str) -> UserSessions | None:
        
        stmt = (
            select(UserSessions).where(
                UserSessions.user_id == user_id,
                UserSessions.hashed_refresh_token == hash_token
            )
        )
        
        return self.db.scalar(stmt)
    
    def revoke(self, session:UserSessions) -> UserSessions:
        
        session.revoke = True
        self.db.flush()
        
        return session
    
       
            
            
        