import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from models.events import Events

logger = get_logger("event-repository")

class EventsRespository:
    
    def __init__(self, db:AsyncSession):
        
        self.db = db
        logger.info("DB initialized")
        
        
    async def create(self, event:Events) -> Events:
        
        self.db.add(event)
        await self.db.flush()
        
        return event
    
    async def get_event_by_id(self, user_id:uuid.UUID, event_id:uuid.UUID) -> Events | None:
        
        stmt = (
            select(Events).where(
                Events.id == event_id,
                Events.user_id == user_id
            )
        )
        
        return await self.db.scalar(stmt)
    
    
    async def get_all_events(self, user_id:uuid.UUID) -> list[Events]:
        
        stmt = (
            select(Events).where(
                Events.user_id == user_id
            )
        )
        
        return list((await self.db.scalars(stmt)).all())
    
    
    async def update_event(self, event:Events, update_data:dict) -> Events:
        
        for key, value in update_data.items():
            setattr(event, key, value)
            
        await self.db.flush()
        
        return event
    
    
    async def delete(self, event:Events):
        
        await self.db.delete(event)
        await self.db.flush()
        
        
    
    
