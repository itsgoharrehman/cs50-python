from numb3rs import validate


def test_valid():
    assert validate("127.0.0.1") is True
    assert validate("255.255.255.255") is True
    assert validate("0.0.0.0") is True
    assert validate("1.2.3.4") is True


def test_first_byte():
    assert validate("256.1.1.1") is False
    assert validate("300.0.0.1") is False


def test_other_bytes():
    assert validate("1.256.1.1") is False
    assert validate("1.1.256.1") is False
    assert validate("1.1.1.256") is False


def test_invalid_strings():
    assert validate("cat") is False
    assert validate("1.2.3") is False
    assert validate("1.2.3.4.5") is False
    assert validate("199.999.999.999") is False
    assert validate("000.001.010.100") is False
