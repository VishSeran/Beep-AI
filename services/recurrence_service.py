from dataclasses import dataclass
from datetime import datetime
from dateutil.rrule import _rrulestr

@dataclass(frozen=True)
class EventOccurence:
    starts_at: datetime
    ends_at: datetime

class RecurrenceService:
    

        
    
        