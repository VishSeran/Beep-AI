
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from models.user_sessions import UserSessions

logger = get_logger("User-session-repository")

class UserSessionsRepository:
    
    def __init__(self, db:AsyncSession):
        
        self.db = db
        logger.info("db has initialted")
        
    async def create(self, session:UserSessions) -> UserSessions:
        
        self.db.add(session)
        await self.db.flush()
        
        return session
    
    async def get_session(self, hash_token:str) -> UserSessions | None:
        
        stmt = (
            select(UserSessions).where(
                UserSessions.hashed_refresh_token == hash_token
            )
        )
        
        return await self.db.scalar(stmt)
    
    async def revoke(self, session:UserSessions) -> UserSessions:
        
        session.revoke = True
        await self.db.flush()
        
        return session
    
       
            
            
        