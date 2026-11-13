from datetime import date
import sys
import inflect

p = inflect.engine()


def main():
    dob_str = input("Date of Birth: ")
    dob = parse_date(dob_str)
    minutes = calculate_minutes(dob, date.today())
    print(format_words(minutes))


def parse_date(date_str):
    try:
        return date.fromisoformat(date_str)
    except ValueError:
        sys.exit("Invalid date")


def calculate_minutes(birth_date, target_date):
    difference = target_date - birth_date
    return difference.days * 24 * 60


def format_words(minutes):
    words = p.number_to_words(minutes, andword="")
    return f"{words.capitalize()} minutes"


if __name__ == "__main__":
    main()
