import csv
import io
import re


def chunk_text(text):
    """Split input into card-sized chunks separated by blank lines."""
    chunks = []
    current_lines = []
    for line in text.splitlines():
        if line.strip():
            current_lines.append(line)
        else:
            if current_lines:
                chunks.append("\n".join(current_lines))
                current_lines = []
    if current_lines:
        chunks.append("\n".join(current_lines))
    return chunks


_HINT_PATTERN = re.compile(r"(\b(?!{{)[^\s(]+)(\s*)\(([^)]+)\)")


def _convert_before_hint_with_state(text, start_index=1):
    """Internal helper that returns converted text and the next cloze index."""
    counter = start_index - 1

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

    converted = _HINT_PATTERN.sub(replacer, text)
    return converted, counter + 1


def convert_before_hint(text):
    """Wrap the word immediately preceding hint parentheses in Anki cloze syntax."""
    converted, _ = _convert_before_hint_with_state(text)
    return converted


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
    chunks = chunk_text(text_value)

    buffer = io.StringIO()
    writer = csv.writer(buffer, quoting=csv.QUOTE_ALL)
    for chunk in chunks:
        converted_chunk, _ = _convert_before_hint_with_state(chunk, start_index=1)
        bold_converted = convert_bold(converted_chunk)
        writer.writerow([bold_converted.replace("\n", "<br>")])
    return buffer.getvalue().encode("utf-8")
