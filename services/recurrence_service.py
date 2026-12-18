
from dataclasses import dataclass
from datetime import date, datetime
from datetime import timezone as dt_timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from dateutil.rrule import rrulestr


@dataclass(frozen=True)
class EventOccurrence:
    starts_at: datetime
    ends_at: datetime
    
    
@dataclass
class AllDayOccurrence:
    occurrence_date: date

class RecurrenceService:
    
    @staticmethod
    def _build_rule(

        starts_at: datetime | date,
        recurrence_rule: str,
        timezone: str = "Asia/Colombo"
    ):
        
        
        if isinstance(starts_at, datetime):

            if starts_at.tzinfo is None or starts_at.utcoffset() is None:
                raise ValueError("starts_at must be timezone-aware")

            try:

                event_timezone = ZoneInfo(timezone)

            except ZoneInfoNotFoundError as e:
                raise ValueError("Invalid event timezone") from e
        
            local_start = starts_at.astimezone(event_timezone)
            
        elif not isinstance(starts_at, date):
            raise TypeError("starts_at must be a date or datetime")
            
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
    def get_next_occurrences(
        cls,
        starts_at: datetime,
        ends_at: datetime,
        recurrence_rule: str,
        timezone: str,
        count: int = 10,
        after: datetime | None = None
    ) -> list[EventOccurrence]:
        
        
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
                EventOccurrence(
                    starts_at=occuence_start,
                    ends_at=occurence_end
                )
            )
            
        return occurrences
    
    
    
    @staticmethod
    def get_occurrences_between(
        starts_at: datetime,
        ends_at: datetime,
        recurrence_rule: str,
        timezone: str,
        window_start: datetime,
        window_end: datetime,
    ) -> list[EventOccurrence]:

        # 1. Validate datetime inputs
        if starts_at.tzinfo is None or starts_at.utcoffset() is None:
            raise ValueError("starts_at must be timezone-aware")

        if ends_at.tzinfo is None or ends_at.utcoffset() is None:
            raise ValueError("ends_at must be timezone-aware")

        if window_start.tzinfo is None or window_start.utcoffset() is None:
            raise ValueError("window_start must be timezone-aware")

        if window_end.tzinfo is None or window_end.utcoffset() is None:
            raise ValueError("window_end must be timezone-aware")

        if ends_at <= starts_at:
            raise ValueError("ends_at must be after starts_at")

        if window_end <= window_start:
            raise ValueError("window_end must be after window_start")

        # 2. Get the event timezone
        try:
            tz = ZoneInfo(timezone)
        except Exception as exc:
            raise ValueError(f"Invalid timezone: {timezone}") from exc

        # 3. Convert event start to its local timezone
        local_start = starts_at.astimezone(tz)

        # 4. Build the recurrence rule
        rule = RecurrenceService._build_rule(
            starts_at=starts_at,
            recurrence_rule=recurrence_rule,
            timezone=timezone,
        )

        # 5. Convert the requested window to event timezone
        local_window_start = window_start.astimezone(tz)
        local_window_end = window_end.astimezone(tz)

        # 6. Calculate the original event duration
        # Use UTC to preserve actual elapsed duration across DST changes.
        duration = (
            ends_at.astimezone(dt_timezone.utc)
            - starts_at.astimezone(dt_timezone.utc)
        )

        # 7. Get every occurrence within the requested window
        occurrence_starts = rule.between(
            local_window_start,
            local_window_end,
            inc=True,
        )

        # 8. Build occurrence objects
        occurrences = []

        for occurrence_start in occurrence_starts:

            # Convert occurrence to event timezone
            occurrence_start = occurrence_start.astimezone(tz)

            # Preserve original event duration
            occurrence_end = (
                occurrence_start.astimezone(dt_timezone.utc)
                + duration
            ).astimezone(tz)

            occurrences.append(
                EventOccurrence(
                    starts_at=occurrence_start,
                    ends_at=occurrence_end,
                )
            )

        return occurrences
    
    
    @classmethod
    def get_next_all_day_occurrences(
        cls,
        starts_at: date,
        recurrence_rule:str,
        timezone: str | None,
        count: int = 10,
        after: date | None = None
        
    ) -> list[AllDayOccurrence]:
        
        
        if not isinstance(starts_at, date) or isinstance(starts_at, datetime):
            raise TypeError("starts_at must be a date")
        
        if count < 1 or count > 100:
            raise ValueError("count must be between 1 and 100")
        
        if not timezone:
            timezone = "Asia/Colombo"
        
        rule = cls._build_rule(
            starts_at,
            recurrence_rule,
            timezone
        )
        
        if after is None:
            after = starts_at
        elif not isinstance(after, date) or isinstance(after, datetime):
            raise ValueError("after must be a date")
        
        occurrence_dates = rule.xafter(
            after,
            count,
            inc=True
        )
        
        occurrences = []
        
        for occurrence_date in occurrence_dates:
            occurrences.append(
                AllDayOccurrence(
                    occurrence_date=occurrence_date
                )
            )
            
            
        return occurrences
        
        
        
