"""Python datetime practice (30 Dec 2026).

Small runnable examples: today's date, adding days with timedelta,
difference between two dates, and formatting with strftime.
"""

from datetime import date, timedelta


def main() -> None:
    today = date.today()
    print("Today:", today.isoformat())

    # timedelta adds or subtracts a span of time from a date.
    next_week = today + timedelta(days=7)
    print("One week later:", next_week.isoformat())

    # Subtracting two dates gives a timedelta; .days is the whole-day count.
    course_end = date(2027, 1, 22)
    remaining = course_end - today
    print("Days until 22 Jan 2027:", remaining.days)

    # strftime formats a date with codes: %d day, %B month name, %Y year.
    print("Formatted:", today.strftime("%d %B %Y"))

    # weekday(): Monday is 0, Sunday is 6.
    print("Weekday number (Mon=0):", today.weekday())


if __name__ == "__main__":
    main()
