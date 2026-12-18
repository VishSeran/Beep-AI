

import uuid

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.exc import SQLAlchemyError
from configs.logger import get_logger
from models.event_occurence import EventOccurrences
from repositories.event_occurrences import EventOccurrencesRepository
from schema.event_occurrence import CreateEventOccurrenceSchema


logger = get_logger("occurrence-service")


class EventOccurrenceService:
    
    def __init__(self, db:AsyncSession):
        
        self.db = db
        self.occurrence_repository = EventOccurrencesRepository(db)
        logger.info("Occurrence repository has initialized")
        
        
        
    async def create_occurrence(self,user_id:uuid.UUID, event_id:uuid.UUID, data:CreateEventOccurrenceSchema) -> EventOccurrences:
        
        
        if not user_id:
            raise ValueError("User ID not found")
        
        if not event_id:
            raise ValueError("Event ID not found")
        
        if not data:
            raise ValueError("event occurrence data not found")
        
        data_dict = data.model_dump()
        
        new_occurrence = EventOccurrences(
            **data_dict,
            user_id = user_id,
            event_id = event_id
            
        )
        logger.info("New event occurrence object has created")
         
        
        try:
         
            occurrence = await self.occurrence_repository.create(new_occurrence)
            logger.info("New event occurrence has created")  
            
            return occurrence
        
        except SQLAlchemyError:
            logger.exception("Database error while new event occurrence creating")
            raise
        
        