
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
        
        
        if id is None:
            raise ValueError("User ID is missing")
        
        try:
            
            stmt = (
                select(User).where(
                    User.id == id
                )
            )
            
            exists_user = self.db.scalar(stmt)
            return exists_user
            
        except SQLAlchemyError:
            logger.exception("Database error in user get by id")
            raise
        
        
    def get_by_email(self, email:str) -> User | None:
            
        if email is None:
            raise ValueError("User email is missing")
        
        try:
                
            stmt = (
                select(User).where(
                    User.email == email
                )
            )
            
            exists_user = self.db.scalar(stmt)
            return exists_user
        
            
        except SQLAlchemyError:
            logger.exception("Database error in user get by email")
            raise
            
        
    def update_name(self, name:str, user:User) -> User:
        
        if not name or not name.strip():
            raise ValueError("Name cannot be empty")
        
        try:
                
            user.name = name.strip()
            self.db.commit()
            self.db.refresh(user)
            logger.info("User's name has updated successfully")
            
            return user
            
        except SQLAlchemyError:
            self.db.rollback()
            logger.exception("Database error in user update name")
            raise
        
    
    def update_password(self, hashed_password:str, user:User) -> User:
        
        if not hashed_password or not hashed_password.strip():
            raise ValueError("Password cannot be empty")
        
        try:
        
            user.hashed_password = hashed_password
            self.db.commit()
            self.db.refresh(user)
            logger.info("User's password has updated successfully")
            
            return user
            
        except SQLAlchemyError:
            self.db.rollback()
            logger.exception("Database error in user update password")
            raise
        
    def delete(self, user:User):
        
        try:
            
            self.db.delete(user)
            self.db.flush()
            logger.info("User has deleted successfully")
            
        except ValueError:
            logger.exception("Value error in delete user")
            raise
            
        except SQLAlchemyError:
            self.db.rollback()
            logger.exception("Database error in delete user")
            raise
        
    
        
        