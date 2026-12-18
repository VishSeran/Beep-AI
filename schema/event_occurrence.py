from datetime import datetime

from pydantic import BaseModel

from enums.enums import EventStatus


class CreateEventOccurrenceSchema(BaseModel):
    
    starts_at: datetime
    ends_at: datetime
    status: EventStatus = EventStatus.SCHEDULED