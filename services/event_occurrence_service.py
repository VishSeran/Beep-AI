

from sqlalchemy.ext.asyncio import AsyncSession
from configs.logger import get_logger
from repositories.event_occurrences import EventOccurrencesRepository


logger = get_logger("occurrence-service")


class EventOccurrenceService:
    
    def __init__(self, db:AsyncSession):
        
        self.db = db
        self.occurrence_repository = EventOccurrencesRepository(db)
        logger.info("Occurrence repository has initialized")