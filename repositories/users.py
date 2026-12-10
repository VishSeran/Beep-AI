
import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from models.users import User

logger = get_logger("user-repository")

class UserRepository:
    
    def __init__(self, db:AsyncSession):
        
        self.db = db
        logger.info("User repository has initiated")
        
        
    async def create(self, user:User) -> User:
 
        self.db.add(user)
        await self.db.flush()

        return user
            
     
    async def get_by_id(self, id:uuid.UUID) -> User | None:

        stmt = (
            select(User).where(
                User.id == id
            )
        )
        
        exists_user = await self.db.scalar(stmt)
        return exists_user
    
        
    async def get_by_email(self, email:str) -> User | None:

        stmt = (
            select(User).where(
                User.email == email
            )
        )
        
        exists_user = await self.db.scalar(stmt)
        return exists_user
        

    async def update_name(self, name:str, user:User) -> User:
 
        user.name = name.strip()
        await self.db.flush()
        
        return user
        
    
    async def update_password(self, hashed_password:str, user:User) -> User:

        user.hashed_password = hashed_password
        await self.db.flush()
        
        return user
            
        
    async def delete(self, user:User):
        
        await self.db.delete(user)
        await self.db.flush()
        
            
            
        
            
       
        
    
        
        