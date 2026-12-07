
import uuid

from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from configs.logger import get_logger
from models.users import User

logger = get_logger("user-repository")

class UserRepository:
    
    def __init__(self, db:Session):
        
        self.db = db
        logger.info("User repository has initiated")
        
        
    def create(self, user:User) -> User:
 
        self.db.add(user)
        self.db.flush()

        return user
            
     
    def get_by_id(self, id:uuid.UUID) -> User | None:

        stmt = (
            select(User).where(
                User.id == id
            )
        )
        
        exists_user = self.db.scalar(stmt)
        return exists_user
    
        
    def get_by_email(self, email:str) -> User | None:

        stmt = (
            select(User).where(
                User.email == email
            )
        )
        
        exists_user = self.db.scalar(stmt)
        return exists_user
        

    def update_name(self, name:str, user:User) -> User:
 
        user.name = name.strip()
        self.db.flush()
        
        return user
        
    
    def update_password(self, hashed_password:str, user:User) -> User:

        user.hashed_password = hashed_password
        self.db.flush()
        
        return user
            
        
    def delete(self, user:User):
        
        self.db.delete(user)
        self.db.flush()
        logger.info("User has deleted successfully")
        
            
            
        
            
       
        
    
        
        