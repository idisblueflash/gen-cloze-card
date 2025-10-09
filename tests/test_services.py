import pytest

from services import convert_bold


@pytest.mark.parametrize(
    "text,expected",
    [
        ("**foo**", "<b>foo</b>"),
        ("Q: What **rule** does a **queue** follow?", "Q: What <b>rule</b> does a <b>queue</b> follow?"),
        ("Q: What does **enqueue (item)** do?", "Q: What does <b>enqueue (item)</b> do?"),
    ],
)
def test_convert_bold(text, expected):
    assert convert_bold(text) == expected
