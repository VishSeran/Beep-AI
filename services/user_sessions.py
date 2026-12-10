
import uuid
from datetime import datetime, timedelta, timezone

from jwt import InvalidTokenError
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from configs.configs import REFRESH_TOKEN_EXPIRES_DAYS
from configs.logger import get_logger
from exceptions.sessions import SessionNotFoundError
from models.user_sessions import UserSessions
from repositories.user_sessions import UserSessionsRepository
from security.jwt import hash_refresh_token

logger = get_logger("user-sessions-service")

class UserSessionsService:
    
    
    def __init__(self, db:AsyncSession):
        
        self.db = db
        self.session_repository = UserSessionsRepository(db)
        logger.info("User sessions repository has initiated")
        
    async def create_session(self, user_id:uuid.UUID, 
                       hashed_refresh_token:str) -> UserSessions:
        
        
        if not user_id:
            raise ValueError("User ID is missing")
        
        if not hashed_refresh_token:
            raise InvalidTokenError("Refresh token not found")
        
        
        now_time = datetime.now(timezone.utc)
        expires_at = now_time + timedelta(days=REFRESH_TOKEN_EXPIRES_DAYS)
        
        new_session = UserSessions(
            
            user_id=user_id,
            hashed_refresh_token=hashed_refresh_token,
            expires_at=expires_at
            
        )
        logger.info("New session object has created")
        
        try:
            session = await  self.session_repository.create(new_session)
            await self.db.commit()
            await self.db.refresh(session)
            
            logger.info("User session created: %s", session.id)
            return session
        
        except SQLAlchemyError:
            await self.db.rollback()
            logger.exception("Database error while creating user session")
            raise
        
        
    async def get_session(self, hashed_refresh_token:str) -> UserSessions | None:
        
        session = await self.session_repository.get_session(hashed_refresh_token)
        return session
        
        
    async def revoke_session(self, refresh_token:str):
        
        hashed_refresh_token = hash_refresh_token(refresh_token)
        session = await self.session_repository.get_session(hashed_refresh_token)
        
        if session is None:
            raise SessionNotFoundError("User session not found")
        
        try:
            
            revoked_session = await self.session_repository.revoke(session)
            await self.db.commit()
            await self.db.refresh(revoked_session)
            logger.info(f"User session has revoked: {revoked_session.id}")
            
            return revoked_session
            
        except SQLAlchemyError:
            await self.db.rollback()
            logger.exception("Database error while revoking the session")
            raise
        
    