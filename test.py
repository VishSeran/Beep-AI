
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from services.recurrence_service import RecurrenceService


def test_print_two_month_occurrences():

    timezone = "Asia/Colombo"
    tz = ZoneInfo(timezone)

    starts_at = datetime(2026, 12, 14, 9, 0, tzinfo=tz)
    ends_at = datetime(2026, 12, 14, 10, 0, tzinfo=tz)

    now = datetime(2026, 12, 14, 0, 0, tzinfo=tz)

    window_end = now + timedelta(days=60)

    occurrences = RecurrenceService.get_occurrences_between(
        starts_at=starts_at,
        ends_at=ends_at,
        recurrence_rule="FREQ=WEEKLY;BYDAY=MO,WE,FR",
        timezone=timezone,
        window_start=now,
        window_end=window_end,
    )

    print("\n========== TWO MONTHS OF RECURRENCES ==========")

    for index, occurrence in enumerate(occurrences, start=1):

        print(f"\nOccurrence #{index}")
        print(f"Start: {occurrence.starts_at.strftime('%Y-%m-%d %A %I:%M %p')}")
        print(f"End:   {occurrence.ends_at.strftime('%Y-%m-%d %A %I:%M %p')}")

    print("\n===============================================")
    print(f"Total occurrences: {len(occurrences)}")


if __name__ == "__main__":
    test_print_two_month_occurrences()
