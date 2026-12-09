

from sqlalchemy.orm import Session
from datetime import datetime, timezone, timedelta

from configs.logger import get_logger
from exceptions.auth_exceptions import (
    EmailNotFoundError,
    InvalidCredentialsError,
)
from exceptions.sessions import RefreshTokenExpiredError, SessionNotFoundError, SessionRevokedError, SessionsError
from exceptions.users import UserNotFoundError
from security.hashing import hash_password, verify_hash_password
from security.jwt import create_access_token, generate_refresh_token, hash_refresh_token
from services.user_service import UserService
from services.user_sessions import UserSessionsService

logger = get_logger("auth-service")


class AuthService:
    
    def __init__(self, db:Session):
        
        self.db= db
        self.user_service = UserService(db)
        self.session_service = UserSessionsService(db)
        logger.info("Auth service has initiated")
        
    def signup(self, name:str, email:str, password:str):
        
        if not name or not name.strip():
            raise ValueError("User's name is missing")
        
        if not email or not email.strip():
            raise ValueError("User's email is missing")
        
        if not password or not password.strip():
            raise ValueError("User's password is missing")
        
        name = name.strip()
        email = email.strip().lower()
        
        hashed_password = hash_password(password)
        
        new_user = self.user_service.create_user(
            name=name,
            email=email,
            hashed_password=hashed_password
        )
        logger.info("New user has signed up")
        
        return new_user
    
    
    def login(self, email:str, password:str):
            
            
            if not email or not email.strip():
                raise EmailNotFoundError("Email not found")
            
            if not password:
                raise InvalidCredentialsError("Password not found")
            
            email = email.strip().lower()
            exisiting_user = self.user_service.get_user_by_email(email)
            
            if exisiting_user is None:
                raise InvalidCredentialsError("Invalid email or password")
            
            is_verified = verify_hash_password(
                password,
                exisiting_user.hashed_password
            )
            
            if not is_verified:
                raise InvalidCredentialsError("Invalid email or password")

            access_token = create_access_token(exisiting_user.id)
            logger.info("Access token has created")
            
            refresh_token = generate_refresh_token()
            logger.info("Refresh token has created")
            
            refresh_hashed_token = hash_refresh_token(refresh_token)
            
            try:

                new_session =  self.session_service.create_session(
                    user_id=exisiting_user.id,
                    hashed_refresh_token=refresh_hashed_token
                )
                
                logger.info(f"New session has created: {new_session.id}")
                
                return {
                    
                    "user": exisiting_user,
                    "access_token": access_token,
                    "refresh_token": refresh_token
                }
                
            except SessionsError:
                logger.exception("Session error while login")
                raise
            
            
    def logout(self, refresh_token:str):
        
      
        if not refresh_token:
            raise ValueError("The token not found")

        revoked_session = self.session_service.revoke_session(
            refresh_token
        )
        logger.info(f"User session has revoked: {revoked_session.id}")
        return revoked_session
    
    
    def refresh_access_token(self, refresh_token:str | None):
        
        if not refresh_token:
            raise ValueError("Refresh token is missing")
        
        hashed_refresh_token = hash_refresh_token(refresh_token)
        session = self.session_service.get_session(hashed_refresh_token)
        
        if not session:
            raise SessionNotFoundError("Session not found")
        
        if session.revoke:
            raise SessionRevokedError("Session has revoked")
        
        now_time = datetime.now(timezone.utc)
        
        if session.expires_at < now_time:
            raise RefreshTokenExpiredError("Refresh token has expired")
        
        user = self.user_service.get_user_by_id(session.user_id)
        
        if not user:
            raise UserNotFoundError("User not found")
        
        new_access_token = create_access_token(session.user_id)
        logger.info("New access token has created")
        return new_access_token
        
        
        