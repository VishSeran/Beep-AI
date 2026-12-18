from datetime import date, datetime

from pydantic import BaseModel

from enums.enums import EventStatus


class CreateEventOccurrenceSchema(BaseModel):
    
    starts_at: datetime | None
    ends_at: datetime | None
    occurrence_date: date | None
    status: EventStatus = EventStatus.SCHEDULED