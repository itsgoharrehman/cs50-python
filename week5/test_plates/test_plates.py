from plates import is_valid


def test_start_letters():
    assert is_valid("CS50") is True
    assert is_valid("50CS") is False
    assert is_valid("50") is False
    assert is_valid("C5") is False


def test_length():
    assert is_valid("C") is False
    assert is_valid("CC") is True
    assert is_valid("CS50") is True
    assert is_valid("HELLOO") is True
    assert is_valid("OUTATIME") is False


def test_numbers_placement():
    assert is_valid("AAA222") is True
    assert is_valid("AAA22A") is False
    assert is_valid("AA22AA") is False


def test_first_number_zero():
    assert is_valid("CS50") is True
    assert is_valid("CS05") is False


def test_punctuation():
    assert is_valid("PI3.14") is False
    assert is_valid("CS 50") is False
    assert is_valid("CS50!") is False
