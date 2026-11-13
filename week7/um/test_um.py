from um import count


def test_single():
    assert count("um") == 1
    assert count("um?") == 1
    assert count("Um, thanks, um...") == 2


def test_case_insensitivity():
    assert count("Um") == 1
    assert count("UM") == 1
    assert count("uM") == 1


def test_substrings():
    assert count("yummy") == 0
    assert count("album") == 0
    assert count("umbrella") == 0
    assert count("instrumentation") == 0


def test_sentence():
    assert count("Um, hello, um, world, yum!") == 2
    assert count("Thanks for the album.") == 0
