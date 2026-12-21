from datetime import date, datetime

from pydantic import BaseModel

from enums.enums import EventStatus


class CreateEventOccurrenceSchema(BaseModel):
    
    title: str | None = None
    starts_at: datetime | None = None
    ends_at: datetime | None = None
    occurrence_date: date | None = None
    status: EventStatus = EventStatus.SCHEDULED