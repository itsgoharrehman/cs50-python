from bank import value


def test_hello():
    assert value("hello") == 0
    assert value("Hello") == 0
    assert value("HELLO") == 0
    assert value("hello, Newman") == 0


def test_h():
    assert value("hi") == 20
    assert value("Hi") == 20
    assert value("hey") == 20
    assert value("How you doing?") == 20


def test_other():
    assert value("Good morning") == 100
    assert value("What's happening?") == 100
    assert value("Greetings") == 100


def test_whitespace():
    assert value("  hello  ") == 0
    assert value("  hey  ") == 20
    assert value("  welcome  ") == 100
