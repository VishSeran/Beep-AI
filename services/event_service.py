import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from exceptions.events import InvalidEventError
from repositories.event import EventsRespository
from schema.event import CreateEventSchema

logger = get_logger("events-service")


class EventsService:
    
    def __init__(self, db:AsyncSession):
        
        self.db = db
        self.events_repository = EventsRespository(db)
        logger.info("Event repository has initiated")
        
    
    async def create_event(self, user_id:uuid.UUID , event:CreateEventSchema):
        
        if not event:
            raise InvalidEventError("Invalid event")
        
        if not user_id:
            raise ValueError("User ID not found")
        
        new_event = 
        
        