from sqlalchemy.orm import Session

from configs.logger import get_logger
from models.events import Events

logger =get_logger("event-repository")

class EventRespository:
    
    def __init__(self, db:Session):
        
        self.db = db
        logger.info("DB initialized")
        
        
    def create(self, event:Events) -> Events:
        
        self.db.add(event)
        self.db.flush()
        
        return event
    
    
