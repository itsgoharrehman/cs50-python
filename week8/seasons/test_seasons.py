from datetime import date
from seasons import calculate_minutes, format_words


def test_calculate_minutes():
    assert calculate_minutes(date(2021, 1, 1), date(2022, 1, 1)) == 525600
    assert calculate_minutes(date(2020, 1, 1), date(2021, 1, 1)) == 527040


def test_format_words():
    assert (
        format_words(525600)
        == "Five hundred twenty-five thousand, six hundred minutes"
    )
    assert (
        format_words(1051200)
        == "One million, fifty-one thousand, two hundred minutes"
    )
