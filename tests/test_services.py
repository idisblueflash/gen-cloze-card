import pytest

from services import build_cloze_deletion_csv, convert_bold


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


def test_build_cloze_deletion_csv():
    text = "Q: Items enter at the rear (concept)\nA: They leave the front (concept)."
    csv_bytes = build_cloze_deletion_csv(text)

    expected = (
        '"Q: Items enter at the {{c1::rear}} (concept)"\r\n'
        '"A: They leave the {{c2::front}} (concept)."\r\n'
    ).encode("utf-8")

    assert csv_bytes == expected


def test_build_cloze_deletion_csv_with_bold():
    text = "Q: Items enter at the **rear** (concept)\nA: They leave the **front** (concept)."
    csv_bytes = build_cloze_deletion_csv(text)

    expected = (
        '"Q: Items enter at the {{c1::<b>rear</b>}} (concept)"\r\n'
        '"A: They leave the {{c2::<b>front</b>}} (concept)."\r\n'
    ).encode("utf-8")

    assert csv_bytes == expected


def test_convert_bold_with_cloze_token():
    assert convert_bold("**{{c3::rear}}**") == "{{c3::<b>rear</b>}}"
