import uuid

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from exceptions.event_occurrence import (
    EventOccurrenceNotFoundError,
    EventOccurrencesNotFoundError,
)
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
        
        
    async def get_occurrence_by_id(self, id: uuid.UUID):
        
        if not id:
            raise ValueError("Event occurrence ID not found")
        
        try:
            
            event_occurrenced = await self.occurrence_repository.get_by_id(id)
            
            if event_occurrenced is None:
                raise EventOccurrenceNotFoundError("Occurrence not found")
            
            logger.info("Occurrence event found")
            return event_occurrenced
            
        except SQLAlchemyError:
            await self.db.rollback()
            logger.exception("Database error while occurrence retrieveing")
            raise
        
        
    async def get_all_by_event_id(self, event_id: uuid.UUID, user_id: uuid.UUID):
        
        if not event_id:
            raise ValueError('Event ID not found')
        
        if not user_id:
            raise ValueError("User ID not found")
        
        try:
            
            all_occurrences = await self.occurrence_repository.get_by_event_id(
                event_id,
                user_id
            )
            
            if all_occurrences is None:
                raise EventOccurrencesNotFoundError("No any events found")
            
            logger.info("Relevant events are fetched successfully")
            return all_occurrences
            
        except SQLAlchemyError:
            await self.db.rollback()
            logger.exception("Database error while all occurrences retrieveing")
            raise
        
        
    async def delete_occurrence(self, occurrence_id: uuid.UUID):
        
        if not occurrence_id:
            raise ValueError('Occurrence ID not found')
        
        try:
            event_occurence = await self.get_occurrence_by_id(occurrence_id)
            await self.occurrence_repository.delete(event_occurence)
            await self.db.commit()
            
            logger.info(f"{occurrence_id} has deleted successfully")
            
        except SQLAlchemyError:
            await self.db.rollback()
            logger.exception("Database error while deleting occurrence")
            raise
        
        
    async def delet_by_event_id(self, event_id:uuid.UUID, user_id:uuid.UUID):
        
        if not event_id:
                    raise ValueError('Event ID not found')
                
        if not user_id:
            raise ValueError("User ID not found")
        
        try:
            
            await self.occurrence_repository.delete_by_event_id(
                event_id,
                user_id
            )
            
            await self.db.commit()
            logger.info(f"Occurrences related to event id:{event_id} has deleted successfully")
            
        except SQLAlchemyError:
            await self.db.rollback()
            logger.exception("Database error while deleting occurrences")
            raise
        
        
        
    async def update_event_occurrences(self)