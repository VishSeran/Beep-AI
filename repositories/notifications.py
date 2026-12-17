
import uuid

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from models.event_notifications import EventNotification

logger = get_logger("notification-repository")
class NotificationRepository:
    
    def __init__(self, db:AsyncSession):
        self.db = db
        logger.info("DB initialized")
    
    async def create(self, notification: EventNotification) -> EventNotification:
        
        self.db.add(notification)
        await self.db.flush()
        
        return notification    
    
    async def update(self, notification: EventNotification, data:dict) -> EventNotification:
        
        for key, value in data.items():
            setattr(notification, key, value)
            
        await self.db.flush()
        
        return notification
    
    async def delete(self, notification: EventNotification):
        
        await self.db.delete(notification)
        await self.db.flush()
        
    async def get_by_id(self, id:uuid.UUID) -> EventNotification | None:
        
        stmt = (
            select(EventNotification).where(
                EventNotification.id == id,
            )
        )
        
        return await self.db.scalar(stmt)
    
    
    async def get_notifications_per_occurence(self, occurrence_id:uuid.UUID) -> list:
        
        stmt = (
            select(EventNotification).where(
                EventNotification.occurrence_id == occurrence_id
            )
        )
        
        return list((await self.db.scalars(stmt)).all())
    
        
    
        
    