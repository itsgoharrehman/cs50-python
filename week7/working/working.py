import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = r"^(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)$"
    match = re.search(pattern, s.strip())
    if not match:
        raise ValueError("Invalid time format")

    h1, m1, mer1, h2, m2, mer2 = match.groups()

    start_time = _format_time(h1, m1, mer1)
    end_time = _format_time(h2, m2, mer2)

    return f"{start_time} to {end_time}"


def _format_time(hour_str, minute_str, meridian):
    hour = int(hour_str)
    minute = int(minute_str) if minute_str is not None else 0

    if not (1 <= hour <= 12):
        raise ValueError("Hour out of range")
    if not (0 <= minute < 60):
        raise ValueError("Minute out of range")

    if meridian == "AM":
        if hour == 12:
            hour = 0
    elif meridian == "PM":
        if hour != 12:
            hour += 12

    return f"{hour:02d}:{minute:02d}"


if __name__ == "__main__":
    main()
