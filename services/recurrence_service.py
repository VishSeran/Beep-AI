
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
    
    
    @classmethod
    def get_next_occurences(
        cls,
        starts_at: datetime,
        ends_at: datetime,
        recurrence_rule: str,
        timezone: str,
        count: int = 10,
        after: datetime | None = None
    ) -> list[EventOccurence]:
        
        
        if ends_at <= starts_at:
            raise ValueError("ends_at must be after starts_at")
        
        if count < 1 or count > 100:
            raise ValueError("count must be between 1 and 100")
        
        rule = cls._build_rule(
            starts_at,
            recurrence_rule,
            timezone
        )
        
        event_timezone = ZoneInfo(timezone)
        local_start = starts_at.astimezone(event_timezone)
        
        duration = ends_at - starts_at
        
        if after is None:
            after = local_start
        
        else:
            
            if after.tzinfo is None or after.utcoffset() is None:
                raise ValueError("after must be timezone-aware")
            
            after = after.astimezone(event_timezone)
            
        ocurrence_starts = rule.xafter(
            after,
            count=count,
            inc=True
        )
        
        occurrences = []
        
        for occuence_start in ocurrence_starts:
            
            occurence_end = occuence_start +  duration
            occurrences.append(
                EventOccurence(
                    starts_at=occuence_start,
                    ends_at=occurence_end
                )
            )
            
        return occurrences