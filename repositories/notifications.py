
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
    
    
        
    
        
    