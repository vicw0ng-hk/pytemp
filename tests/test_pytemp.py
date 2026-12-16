from pytemp import greet


def test_greet_default() -> None:
    assert greet() == "Hello, world!"


def test_greet_by_name() -> None:
    assert greet("Ada") == "Hello, Ada!"
