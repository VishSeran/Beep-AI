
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
    
    