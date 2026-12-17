
import uuid

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from models.event_occurence import EventOccurrences

logger = get_logger("Event-occurrence-repository")

class EventOccurrencesRepository:
    
    def __init__(self, db:AsyncSession):
        
        self.db = db
        logger.info("Database has initiated")
        
    async def create(self, event_occurrence: EventOccurrences) -> EventOccurrences:
        
        self.db.add(event_occurrence)
        await self.db.flush()
        
        return event_occurrence
    
    
    async def get_by_id(self, id: uuid.UUID) -> EventOccurrences | None:
        
        stmt = (
            select(EventOccurrences).where(
                EventOccurrences.id == id
            )
        )
        
        return await self.db.scalar(stmt)
    
    
    async def get_by_event_id(self, event_id: uuid.UUID , user_id: uuid.UUID) -> list:
        
        stmt = (
            select(EventOccurrences).where(
                EventOccurrences.event_id == event_id,
                EventOccurrences.user_id == user_id
            )
        )
        
        return list((await self.db.scalars(stmt)).all())
    
    
    async def update(self, event_occurrence: EventOccurrences, data:dict) -> EventOccurrences:
        
        for key, value in data.items():
            setattr(event_occurrence, key, value)
            
        await self.db.flush()
        return event_occurrence
    
    
    async def delete(self, event_occurrence: EventOccurrences):
        
        await self.db.delete(event_occurrence)
        await self.db.flush()
        
        
    async def delete_by_event_id(self, event_id:uuid.UUID, user_id: uuid.UUID):
        
        stmt = (
            
            delete(EventOccurrences).where(
                EventOccurrences.event_id == event_id,
                EventOccurrences.user_id == user_id
            )
        )
        
        await self.db.execute(stmt)
        await self.db.flush()