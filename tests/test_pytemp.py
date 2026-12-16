from hypothesis import given
from hypothesis import strategies as st

from pytemp import greet


def test_greet_default() -> None:
    assert greet() == "Hello, world!"


def test_greet_by_name() -> None:
    assert greet("Ada") == "Hello, Ada!"


@given(st.text())
def test_greet_preserves_name_verbatim(name: str) -> None:
    result = greet(name)

    assert result.startswith("Hello, ")
    assert result.endswith("!")
    assert result.removeprefix("Hello, ").removesuffix("!") == name
