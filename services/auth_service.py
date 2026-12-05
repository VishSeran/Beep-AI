from sqlalchemy.orm import Session

from configs.logger import get_logger
from security.hashing import hash_password
from services.user_service import UserService


logger = get_logger("auth-service")


class AuthService:
    
    def __init__(self, db:Session):
        
        self.db= db
        self.user_service = UserService(db)
        logger.info("Auth service has initiated")
        
    def signup(self, name:str, email:str, password:str):
        
        try:
            
            if not name or name.strip():
                raise ValueError("User's name is missing")
            
            if not email or email.strip():
                raise ValueError("User's email is missing")
            
            if not password or password.strip():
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
        
            
        except ValueError:
            logger.exception("Value error in signup")
        
        except Exception:
            logger.exception("Error in signup")
            raise
        