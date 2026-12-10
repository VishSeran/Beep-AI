from datetime import datetime

from pydantic import BaseModel, Field

from enums.enums import EventCategories, EventPriority


class CreateEventSchema(BaseModel):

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
    recurrence_rule: str | None = None