
from dataclasses import dataclass
from datetime import datetime
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from dateutil.rrule import rrulestr

@dataclass(frozen=True)
class EventOccurence:
    starts_at: datetime
    ends_at: datetime

class RecurrenceService:
    
    @staticmethod
    def _build_rule(

        starts_at: datetime,
        recurrence_rule: str,
        timezone: str = "Asia/Colombo"
    ):

        if starts_at.tzinfo is None or starts_at.utcoffset() is None:
            raise ValueError("starts_at must be timezone-aware")

        try:

            event_timezone = ZoneInfo(timezone)

        except ZoneInfoNotFoundError as e:
            raise ValueError("Invalid event timezone") from e
    
        local_start = starts_at.astimezone(event_timezone)
        
        if not recurrence_rule or not recurrence_rule.strip():
            raise ValueError ("Recurrence rule cannot be empty")
        
        try:
            
            rule = rrulestr(
                recurrence_rule,
                dtstart=local_start,
                forceset=False,
                compatible=False
            )
    
        except (ValueError, TypeError, OverflowError) as exc:
            raise ValueError("Invalid recurrence rule") from exc
        
        return rule
    
    @classmethod
    def validate_rule(
        cls,
        starts_at: datetime,
        recurrence_rule: str,
        timezone: str
    ) -> bool:
        
        cls._build_rule(
            starts_at,
            recurrence_rule,
            timezone
        )
        
        return True