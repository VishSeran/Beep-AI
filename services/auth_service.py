from sqlalchemy.orm import Session

from configs.logger import get_logger
from services.user_service import UserService


logger = get_logger("auth-service")


class AuthService:
    
    def __init__(self, db:Session):
        
        self.db= db
        self.user_service = UserService(db)
        logger.info("Auth service has initiated")
        
    def signup(self, name:str, email:str, password:str):
        
        