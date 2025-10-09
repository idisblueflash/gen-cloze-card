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

        # Preserve surrounding asterisks (e.g. **word**) so bold markup can be applied later.
        leading_asterisks = len(word) - len(word.lstrip("*"))
        trailing_asterisks = len(word) - len(word.rstrip("*"))

        end_index = len(word) - trailing_asterisks if trailing_asterisks else len(word)
        core_word = word[leading_asterisks:end_index]

        if not core_word:
            return match.group(0)

        counter += 1
        prefix = "*" * leading_asterisks
        suffix = "*" * trailing_asterisks
        return f"{prefix}{{{{c{counter}::{core_word}}}}}{suffix}{spacing}({hint})"

    pattern = re.compile(r"(\b(?!{{)[^\s(]+)(\s*)\(([^)]+)\)")
    return pattern.sub(replacer, text)


_CLOZE_PATTERN = re.compile(r"\{\{c(\d+)::(.+?)}}$")


def convert_bold(text):
    """Replace **word** style highlights with HTML bold tags."""

    def replacer(match):
        inner = match.group(1)
        cloze_match = _CLOZE_PATTERN.fullmatch(inner)
        if cloze_match:
            index, content = cloze_match.groups()
            return f"{{{{c{index}::<b>{content}</b>}}}}"
        return f"<b>{inner}</b>"

    return re.sub(r"\*\*(.+?)\*\*", replacer, text)


def build_csv(text_value):
    """Create CSV content with one quoted row per non-empty card line."""
    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_ALL)
    for line in text_value.splitlines():
        stripped = line.strip()
        if stripped:
            writer.writerow([stripped])
    return buffer.getvalue().encode("utf-8")


def build_cloze_deletion_csv(text_value):
    """Create a CSV with each chunk converted to cloze deletions."""
    converted = convert_before_hint(text_value)
    converted = convert_bold(converted)
    chunks = chunk_text(converted)

    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_ALL)
    for chunk in chunks:
        writer.writerow([chunk])
    return buffer.getvalue().encode("utf-8")
