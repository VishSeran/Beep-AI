
import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from configs.logger import get_logger
from models.users import User

logger = get_logger("user-repository")

class UserRepository:
    
    def __init__(self, db:Session):
        
        self.db = db
        logger.info("User repository has initiated")
        
        
    def create(self, user:User) -> User:
        
        try:
            
            self.db.add(user)
            self.db.commit()
            self.db.refresh(user)
            logger.info("New user has created successfully")
            
            return user
            
        except Exception:
            logger.exception("Error in user create")
            raise
        
        
    def get_by_id(self, id:uuid.UUID) -> User | None:
        
        try:
            
            if id is None:
                raise ValueError("User ID is missing")
            
            stmt = (
                select(User).where(
                    User.id == id
                )
            )
            
            exists_user = self.db.scalar(stmt)
            return exists_user
        
        except ValueError:
            logger.exception("Value error in user get by id")
            raise
            
        except Exception:
            logger.exception("Error in user get by id")
            raise
        
        
    def get_by_email(self, email:str) -> User | None:
            
            try:
                
                if email is None:
                    raise ValueError("User email is missing")
                
                stmt = (
                    select(User).where(
                        User.email == email
                    )
                )
                
                exists_user = self.db.scalar(stmt)
                return exists_user
            
            except ValueError:
                logger.exception("Value error in user get by id")
                raise
                
            except Exception:
                logger.exception("Error in user get by id")
                raise
            
        
    def update_name(self, name:str, user:User) -> User:
        
        try:
            
            if not name or not name.strip():
                raise ValueError("Name cannot be empty")
            
            user.name = name.strip()
            self.db.commit()
            self.db.refresh(user)
            logger.info("User's name has updated successfully")
            
            return user
            
        except ValueError:
            logger.exception("Value error in update name")
            raise
            
        except Exception:
            self.db.rollback()
            logger.exception("Error in update name")
            raise
        
    
    def update_password(self, hashed_password:str, user:User) -> User:
        
        try:
            
            if not hashed_password or not hashed_password.strip():
                raise ValueError("Password cannot be empty")
            
            user.hashed_password = hashed_password
            self.db.commit()
            self.db.refresh(user)
            logger.info("User's password has updated successfully")
            
            return user
            
        except ValueError:
            logger.exception("Value error in update password")
            raise
            
        except Exception:
            self.db.rollback()
            logger.exception("Error in update password")
            raise   
        
    def delete(self, user:User):
        
        try:
            
            self.db.delete(user)
            self.db.commit()
            logger.info("User has deleted successfully")
            
        except ValueError:
            logger.exception("Value error in delete user")
            raise
            
        except Exception:
            self.db.rollback()
            logger.exception("Error in delete user")
            raise 
        
    
        
        