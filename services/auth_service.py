from sqlalchemy.orm import Session

from configs.logger import get_logger
from exceptions.auth_exceptions import EmailNotFoundError, InvalidCredentialsError, UserNotExistsError
from repositories.users import UserRepository
from security.hashing import hash_password, verify_hash_password
from security.jwt import create_access_token, generate_refresh_token, hash_refresh_token
from services.user_service import UserService


logger = get_logger("auth-service")


class AuthService:
    
    def __init__(self, db:Session):
        
        self.db= db
        self.user_service = UserService(db)
        self.user_repository = UserRepository(db)
        logger.info("Auth service has initiated")
        
    def signup(self, name:str, email:str, password:str):
        
        if not name or not name.strip():
            raise ValueError("User's name is missing")
        
        if not email or not email.strip():
            raise ValueError("User's email is missing")
        
        if not password or not password.strip():
            raise ValueError("User's password is missing")
        
        name = name.strip()
        email = email.strip()
        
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
            
            if not password or not password.strip():
                raise InvalidCredentialsError("Password not found")
            
            exisiting_user = self.user_repository.get_by_email(email)
            
            if exisiting_user is None:
                raise UserNotExistsError("User not registered")
            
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

            new_session = 
            
        
        
        