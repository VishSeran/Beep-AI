import uuid

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from configs.logger import get_logger
from exceptions.events import InvalidEventError
from models.events import Events
from enums.enums import EventStatus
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
        
        event_data = event.model_dump()
        
        new_event = Events(
            
            **event_data,
            user_id=user_id,
            status= EventStatus.PENDING.value
            
        )
        logger.info("New event object has created")
        
        try:
            
            created_event = await self.events_repository.create(new_event)
            await self.db.commit()
            await self.db.refresh(created_event)
            logger.info("New event has created successfully")
            
            return created_event
        
        except SQLAlchemyError:
            await self.db.rollback()
            logger.info("Database error while creating new event")
            raise
        
        