import uuid

from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from configs.logger import get_logger
from enums.enums import EventStatus
from exceptions.events import EventNotFoundError, InvalidEventError
from models.event_occurence import EventOccurrences
from models.events import Events
from repositories.event import EventsRespository
from schema.event import CreateEventSchema, UpdateEventSchema
from schema.event_occurrence import CreateEventOccurrenceSchema
from services.event_occurrence_service import EventOccurrenceService
from services.recurrence_service import AllDayOccurrence, EventOccurrence, RecurrenceService

logger = get_logger("events-service")


class EventsService:
    
    def __init__(self, db:AsyncSession):
        
        self.db = db
        self.events_repository = EventsRespository(db)
        logger.info("Event repository has initiated")
        self.event_occurrence_service = EventOccurrenceService(db)
        logger.info("Event Occurrence service has initiated")
    
    async def create_event(self, user_id:uuid.UUID , event:CreateEventSchema, count: int) -> Events:
        
        if not event:
            raise InvalidEventError("Invalid event")
        
        if not user_id:
            raise ValueError("User ID not found")
        
        if event.ends_at and event.starts_at and event.ends_at <= event.starts_at:
            raise InvalidEventError("Event end time must be after start time")
        
        if event.is_all_day and event.starts_at or event.ends_at:
            raise InvalidEventError("All-day event must not include start or end time")
        
        if not event.is_all_day and not event.starts_at or not event.ends_at:
            raise InvalidEventError("Start or end time not found")
        
        event_data = event.model_dump()

        new_event = Events(
            
            **event_data,
            user_id=user_id,
            status= EventStatus.PENDING.value
            
        )
        
        logger.info("New event object has created")
        
        event_occurrences: list[EventOccurrence] | list[AllDayOccurrence] | EventOccurrences
        
        if event.is_recurring and event.recurrence_rule and not event.is_all_day:
            
            event_occurrences = RecurrenceService.get_next_occurrences(
                
                event.starts_at,
                event.ends_at,
                event.recurrence_rule,
                event.timezone
            
            )
            
            for event_occurrence in event_occurrences:
                occurrence_data = CreateEventOccurrenceSchema(
                    starts_at=event_occurrence.starts_at,
                    ends_at=event_occurrence.ends_at
                )
                
                try:
                    
                    created_occurrences = await self.event_occurrence_service.create_occurrence(
                        user_id,
                        new_event.id,
                        occurrence_data
                    )
                    
                except SQLAlchemyError:
                    await self.db.rollback()
                    logger.exception("Database error while creating event occurrences")
                    raise
            
        elif event.is_recurring and event.recurrence_rule and event.is_all_day and event.event_date:
            
            event_occurrences = RecurrenceService.get_next_all_day_occurrences(
                event.event_date,
                event.recurrence_rule,
                event.timezone,
                count
            )
            
            try:
                                
                created_occurrences = await self.event_occurrence_service.create_occurrence(
                    user_id,
                    new_event.id,
                    occurrence_data
                )
                
            except SQLAlchemyError:
                await self.db.rollback()
                logger.exception("Database error while creating event occurrences")
                raise
            
        elif not event.is_recurring and not event.recurrence_rule and event.is_all_day and event.event_date:
            
            
            occurrence_event_data = CreateEventOccurrenceSchema(
                occurrence_date= event.event_date
            )
            
            try:
            
                created_occurrences = await self.event_occurrence_service.create_occurrence(
                    user_id,
                    new_event.id,
                    occurrence_event_data
                )
            
            except SQLAlchemyError:
                await self.db.rollback()
                logger.exception("Database error while creating event occurrences")
                raise
            
        elif not event.is_recurring and not event.recurrence_rule and not event.is_all_day and event.event_date:
            
            occurrence_event_data = CreateEventOccurrenceSchema(
                starts_at=event.starts_at,
                ends_at=event.ends_at
            )
            
            
            try:
                
                created_occurrences = await self.event_occurrence_service.create_occurrence(
                    user_id,
                    new_event.id,
                    occurrence_event_data
                    
                )
                
            except SQLAlchemyError:
                await self.db.rollback()
                logger.exception("Database error while creating event occurrences")
                raise
            
        else:
            raise ValueError("Invalid input detected")
        
        try:
            
            created_event = await self.events_repository.create(new_event)
            await self.db.commit()
            await self.db.refresh(created_event)
            await self.db.refresh(created_occurrences)
            logger.info("New event has created successfully")
            
            return created_event
        
        except SQLAlchemyError:
            await self.db.rollback()
            logger.info("Database error while creating new event")
            raise
        
        
    async def update_event(self, 
                           user_id:uuid.UUID , 
                           event_id:uuid.UUID, update_event_data:UpdateEventSchema) -> Events:
            
            if not event_id:
                raise InvalidEventError("Invalid event")
            
            if not user_id:
                raise ValueError("User ID not found")
            
            event_data = update_event_data.model_dump()
            
            try:
                
                existing_event = await self.events_repository.get_event_by_id(
                    user_id,
                    event_id
                )
                
                if not existing_event:
                    raise EventNotFoundError("Event not found")
                
                logger.info("Existing event has fetched successfully")
                
                new_starts_at = event_data.get(
                                "starts_at",
                                existing_event.starts_at
                                )
                
                new_ends_at = event_data.get(
                    "ends_at",
                    existing_event.ends_at
                )
                
                if new_ends_at <= new_starts_at:
                    raise InvalidEventError("Event end time must be after start time")
                
                updated_event = await self.events_repository.update_event(
                    existing_event,
                    event_data
                )
                await self.db.commit()
                await self.db.refresh(updated_event)
                
                logger.info("Event has updated successfully")
                return updated_event
                
            
            except SQLAlchemyError:
                await self.db.rollback()
                logger.info("Database error while creating new event")
                raise
            
            
            
    async def delete_event(self, user_id: uuid.UUID, event_id:uuid.UUID):
        
        if not user_id:
            raise ValueError("User ID not found")
        
        if not event_id:
            raise ValueError("Event ID not found")
        
        try:
            
            event = await self.events_repository.get_event_by_id(user_id, event_id)
            
            if not event:
                raise EventNotFoundError("Event not found")
            
            logger.info("Existing event fetched successfully")
            
            await self.events_repository.delete(event)
            await self.db.commit()
            logger.info("Event deleted successfully")
            
            
        except SQLAlchemyError:
            await self.db.rollback()
            logger.exception("Database error while event deleting")
            raise
        
        
    async def get_all_events(self, user_id:uuid.UUID) -> list:
        
        if not user_id:
            raise ValueError("User ID not found")
        
        try:
        
            events = await self.events_repository.get_all_events(user_id)
            
        except SQLAlchemyError:
            logger.info("Database error while fetching events")
            raise
        
        if events is None:
            logger.info("No any events")
            
        logger.info("Events are fetched")
        return events
    
    
    async def get_event_by_id(self, event_id:uuid.UUID, user_id:uuid.UUID):
        
        if not event_id:
            raise InvalidEventError("Invalid event")
        
        if not user_id:
            raise ValueError("User ID not found")
        
        try:
            
            event = await self.events_repository.get_event_by_id(
                user_id,
                event_id
            )
            
            if event is None:
                logger.info("No any events")
                        
            logger.info("Event is fetched")
            return event
            
        except SQLAlchemyError:
            logger.info("Database error while fetching event")
            raise
        
        
        
        