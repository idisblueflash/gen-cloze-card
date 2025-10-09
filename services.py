import csv
import io
import re


def chunk_text(text):
    """Split incoming text into non-empty, trimmed lines for chunk-ready cards."""
    lines = []
    for line in text.splitlines():
        trimmed = line.strip()
        if trimmed:
            lines.append(trimmed)
    return lines


def convert_before_hint(text):
    """Wrap the word immediately preceding hint parentheses in Anki cloze syntax."""
    counter = 0

    def replacer(match):
        nonlocal counter
        word = match.group(1)
        spacing = match.group(2)
        hint = match.group(3)

        # Ensure spacing defaults to a single space for readability.
        spacing = spacing if spacing else " "

        counter += 1
        return f"{{{{c{counter}::{word}}}}}{spacing}({hint})"

    pattern = re.compile(r"(\b(?!{{)[^\s(]+)(\s*)\(([^)]+)\)")
    return pattern.sub(replacer, text)


def convert_bold(text):
    """Replace **word** style highlights with HTML bold tags."""
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)


def build_csv(text_value):
    """Create CSV content with one quoted row per non-empty card line."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_ALL)
    for line in text_value.splitlines():
        stripped = line.strip()
        if stripped:
            writer.writerow([stripped])
    return buffer.getvalue().encode("utf-8")
