from twttr import shorten


def test_lowercase():
    assert shorten("twitter") == "twttr"
    assert shorten("hello world") == "hll wrld"


def test_uppercase():
    assert shorten("TWITTER") == "TWTTR"
    assert shorten("PYTHON") == "PYTHN"


def test_numbers():
    assert shorten("12345") == "12345"
    assert shorten("cs50") == "cs50"


def test_punctuation():
    assert shorten("hello, world!") == "hll, wrld!"
    assert shorten("what's up?") == "wht's p?"
