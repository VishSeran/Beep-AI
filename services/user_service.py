
from sqlalchemy.orm import Session

from configs.logger import get_logger
from exceptions.auth_exceptions import EmailAlreadyExistsError, EmailNotFoundError, InvalidCredentialsError, UserNotExistsError
from models.users import User
from repositories.users import UserRepository
from security.hashing import verify_hash_password

logger = get_logger("user-service")

class UserService:
    
    def __init__(self, db:Session):
        
        self.db = db
        self.user_repository = UserRepository(db)
        logger.info("User service has initiated")
        
    def create_user(self, name: str, email: str, hashed_password: str):
    
        existing_user = self.user_repository.get_by_email(email)
        
        if existing_user:
            
            logger.warning(
                "A user with this email already exists"
            )
            raise EmailAlreadyExistsError(
                "A user with this email already exists"
            )
            
        new_user = User(
            name=name,
            email=email,
            hashed_password=hashed_password
        )
        
        logger.info("New user object has created")

        user = self.user_repository.create(new_user)
        logger.info("New user has created")
        
        return user
    
    
    def verify_user(self, email:str, password:str):
        
        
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
        
        
        
        
            
        