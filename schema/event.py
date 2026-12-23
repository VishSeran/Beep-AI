from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field

from enums.enums import EventCategories, EventPriority


class CreateEventSchema(BaseModel):
    
    
    model_config = ConfigDict(
        json_encoders={
            datetime: lambda value: value.isoformat()
        }
    )

    title: str = Field(min_length=1, max_length=100)
    description: str | None = None
    category: EventCategories = EventCategories.PERSONAL
    location: str | None = None
    priority: EventPriority = EventPriority.NORMAL

    starts_at: datetime
    ends_at: datetime | None = None
    timezone: str = "Asia/Colombo"

    is_all_day: bool = False
    is_recurring: bool = False
    event_date: date | None = None
    recurrence_rule: str | None = None
    

class UpdateEventSchema(BaseModel):

    model_config = ConfigDict(extra="forbid")

    title: str | None = None
    description: str | None = None
    category: EventCategories | None = None
    location: str | None = None
    priority: EventPriority | None = None

    starts_at: datetime | None = None
    ends_at: datetime | None = None
    timezone: str | None = None

    is_all_day: bool | None = None
    is_recurring: bool | None = None
    event_date: date | None = None
    recurrence_rule: str | None = None