
from sqlalchemy.orm import Session

from configs.logger import get_logger
from models.users import User
from repositories.users import UserRepository

logger = get_logger("user-service")

class UserService:
    
    def __init__(self, db:Session):
        
        self.db = db
        self.user_repository = UserRepository(db)
        logger.info("User service has initiated")
        
    def create_user(self, name: str, email: str, hashed_password: str):
        
        try:
            
            new_user = User(
                name=name,
                email=email,
                hashed_password=hashed_password
            )
            logger.info("New user object has created")
            
            existing_user = self.user_repository.get_by_email(email)
            
            if existing_user:
                
                logger.warning(
                    f"A user with this email already exists: {email}"
                )
                raise ValueError(
                    f"A user with this email already exists: {email}"
                )
            
            user = self.user_repository.create(new_user)
            logger.info("New user has created")
            
            return user
        
        except ValueError:
            logger.exception("Value error in create user")
            raise
        
        except Exception:
            logger.exception("Error in create user")
            raise