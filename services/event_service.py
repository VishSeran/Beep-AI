from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from repositories.event import EventsRespository

logger = get_logger("events-service")


class EventsService:
    
    def __init__(self, db:AsyncSession):
        
        self.db = db
        self.events_repository = EventsRespository(db)
        logger.info("Event repository has initiated")
        
    
    async def create_event(self, )