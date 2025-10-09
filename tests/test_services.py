import pytest

from services import build_cloze_deletion_csv, chunk_text, convert_bold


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


def test_chunk_text_splits_on_blank_lines():
    text = (
        "Q: What does the function **Queue()** do?\n"
        "A: Creates a new empty (adj) queue.\n"
        "\n"
        "Q: What does **enqueue(item)** do?  \n"
        "A: Adds(verb) a new item to the rear of the queue."
    )
    expected = [
        "Q: What does the function **Queue()** do?\nA: Creates a new empty (adj) queue.",
        "Q: What does **enqueue(item)** do?  \nA: Adds(verb) a new item to the rear of the queue.",
    ]
    assert chunk_text(text) == expected


def test_build_cloze_deletion_csv():
    text = "Q: Items enter at the rear (concept)\nA: They leave the front (concept)."
    csv_bytes = build_cloze_deletion_csv(text)

    expected = (
        '"Q: Items enter at the {{c1::rear}} (concept)<br>A: They leave the {{c2::front}} (concept)."\r\n'
    ).encode("utf-8")

    assert csv_bytes == expected

def test_build_cloze_deletion_with_cards():
    text = "Q: **Where** do **new items** enter in a **queue**?  \nA: At the rear (concept).\n\nQ: From **where** are items **removed** in a **queue**?  \nA: From the front (concept)."
    csv_bytes = build_cloze_deletion_csv(text)

    expected = (
        '"Q: <b>Where</b> do <b>new items</b> enter in a <b>queue</b>?  <br>'
        'A: At the {{c1::rear}} (concept)."\r\n'
        '"Q: From <b>where</b> are items <b>removed</b> in a <b>queue</b>?  <br>'
        'A: From the {{c1::front}} (concept)."\r\n'
    ).encode("utf-8")

    assert csv_bytes == expected


def test_build_cloze_deletion_csv_with_bold():
    text = "Q: Items enter at the **rear**, \nA: They leave the **front** (concept)."
    csv_bytes = build_cloze_deletion_csv(text)

    expected = (
        '"Q: Items enter at the <b>rear</b>, <br>'
        'A: They leave the {{c1::<b>front</b>}} (concept)."\r\n'
    ).encode("utf-8")

    assert csv_bytes == expected


def test_build_cloze_deletion_csv_resets_index_per_chunk():
    text = (
        "Q: Items enter at the rear (concept)\n"
        "A: They leave the front (concept).\n"
        "\n"
        "Q: Another item sits at the head (concept)\n"
        "A: It exits through the tail (concept)."
    )
    csv_bytes = build_cloze_deletion_csv(text)

    expected = (
        '"Q: Items enter at the {{c1::rear}} (concept)<br>'
        'A: They leave the {{c2::front}} (concept)."\r\n'
        '"Q: Another item sits at the {{c1::head}} (concept)<br>'
        'A: It exits through the {{c2::tail}} (concept)."\r\n'
    ).encode("utf-8")

    assert csv_bytes == expected


def test_convert_bold_with_cloze_token():
    assert convert_bold("**{{c3::rear}}**") == "{{c3::<b>rear</b>}}"
