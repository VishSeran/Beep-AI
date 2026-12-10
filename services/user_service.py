
import uuid

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from exceptions.auth_exceptions import EmailAlreadyExistsError
from exceptions.users import UserNotFoundError
from models.users import User
from repositories.users import UserRepository
from security.hashing import hash_password

logger = get_logger("user-service")

class UserService:
    
    def __init__(self, db:AsyncSession):
        
        self.db = db
        self.user_repository = UserRepository(db)
        logger.info("User service has initiated")
        
    async def create_user(self, name: str, email: str, hashed_password: str):
    
        existing_user = await self.user_repository.get_by_email(email)
        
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

        try:
            
            user = await self.user_repository.create(new_user)
            await self.db.commit()
            await self.db.refresh(user)
            logger.info("User created: %s", user.id)
            
            return user
        
        except SQLAlchemyError:
            await self.db.rollback()
            logger.exception("Database error while creating user")
            raise
    
    
    async def get_user_by_id(self, user_id:uuid.UUID) -> User | None:
            
        if not user_id:
            raise ValueError("User id is missing")

        user = await self.user_repository.get_by_id(user_id)
        return user
                
    
    async def get_user_by_email(self, email:str) -> User | None:
        
        if not email:
            raise ValueError("Email is missing")
         
        user = await self.user_repository.get_by_email(email)
        return user

    async def update_username(self, updatename: str, user_id:uuid.UUID) -> User:
        
        if not updatename or not updatename.strip():
            raise ValueError("Name cannot be empty")
        
        if not user_id:
            raise ValueError("User id is missing")
        
        user = await self.user_repository.get_by_id(user_id)
        
        if not user:
            raise UserNotFoundError("User not found")
            
        try:
            
            updated_user = await self.user_repository.update_name(updatename, user)
            await self.db.commit()
            await self.db.refresh(updated_user)
            
            logger.info("User's name has updated successfully")
            return updated_user
            
        except SQLAlchemyError:
            await self.db.rollback()
            logger.exception("Database error while updating user")
            raise
        
        
    async def update_password(self, updated_password: str, user_id:uuid.UUID) -> User:
            
        if not updated_password:
            raise ValueError("Password cannot be empty")
        
        if not user_id:
            raise ValueError("User id is missing")
        
        user = await self.user_repository.get_by_id(user_id)
        
        if not user:
            raise UserNotFoundError("User not found")
        
        updated_hash_pass = hash_password(updated_password)
            
        try:
            
            updated_user = await self.user_repository.update_password(updated_hash_pass, user)
            await self.db.commit()
            await self.db.refresh(updated_user)
            
            logger.info("User's password has updated successfully")
            return updated_user
            
        except SQLAlchemyError:
            await self.db.rollback()
            logger.exception("Database error in user update password")
            raise
            
            
                
    async def delete_user(self, user_id: uuid.UUID):
        
        if not user_id:
            raise ValueError("User id is missing")
        
        user = await self.user_repository.get_by_id(user_id)
        
        if not user:
            raise UserNotFoundError("User not found")
        
        try:
            await self.user_repository.delete(user)
            await self.db.commit()
            logger.info("User has deleted successfully")
            
        except SQLAlchemyError:
            await self.db.rollback()
            logger.exception("Database error in user get by id")
            raise
            
        
    
    
    
    
        
        
        
        
            
        