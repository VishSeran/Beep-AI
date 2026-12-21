
import uuid

from pydantic import BaseModel

from schema.event import CreateEventSchema


class CreateNewEventRequest(BaseModel):
    
    event_data: CreateEventSchema
    count: int = 10
    
    
class CreateNewEventResponse(BaseModel):
    
    event_id: uuid.UUID
    message: str