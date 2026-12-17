
from datetime import datetime
from zoneinfo import ZoneInfo

from services.recurrence_service import RecurrenceService


def test_weekly_recurrence():

    timezone = "Asia/Colombo"
    tz = ZoneInfo(timezone)

    starts_at = datetime(
        2026, 12, 14, 9, 0,
        tzinfo=tz,
    )

    ends_at = datetime(
        2026, 12, 14, 10, 0,
        tzinfo=tz,
    )

    occurrences = RecurrenceService.get_next_occurrences(
        starts_at=starts_at,
        ends_at=ends_at,
        recurrence_rule="FREQ=WEEKLY;BYDAY=MO,WE,FR",
        timezone=timezone,
        count=6,
    )

    assert len(occurrences) == 6

    for occurrence in occurrences:
        print(
            occurrence.starts_at,
            occurrence.ends_at,
        )

        assert occurrence.starts_at.hour == 9
        assert occurrence.ends_at.hour == 10
