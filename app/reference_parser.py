import re
from typing import Optional
from pydantic import BaseModel


class ParsedReference(BaseModel):
    book: str
    chapter: int
    start_verse: int
    end_verse: int


# Regex patterns for different common forms
REFERENCE_COLON_PATTERN = re.compile(
    r"""
    ^\s*
    (?P<book>[1-3]?\s*[A-Za-z ]+?)   # Book name: "John", "1 Corinthians"
    \s+
    (?P<chapter>\d+)                 # Chapter: 3
    \s*
    :
    \s*
    (?P<start>\d+)                   # Verse start: 16
    (?:\s*[-–]\s*(?P<end>\d+))?      # Optional range: -18
    \s*$
    """,
    re.VERBOSE,
)

REFERENCE_WORDY_PATTERN = re.compile(
    r"""
    ^\s*
    (?P<book>[1-3]?\s*[A-Za-z ]+?)      # "John", "1 Corinthians"
    \s+
    chapter\s+
    (?P<chapter>\d+)
    \s+
    verses?                             # "verse" or "verses"
    \s+
    (?P<start>\d+)
    (?:\s*(?:to|-|–)\s*(?P<end>\d+))?   # "to 18" or "-18"
    \s*$
    """,
    re.VERBOSE | re.IGNORECASE,
)


def parse_reference(text: str) -> Optional[ParsedReference]:
    """
    Parse various reference formats into (book, chapter, start_verse, end_verse).

    Supports:
    - "John 3:16"
    - "John 3:16-18"
    - "John chapter 3 verse 16"
    - "John chapter 3 verses 16 to 18"
    """
    text = text.strip()

    # Try "John 3:16-18"
    m = REFERENCE_COLON_PATTERN.match(text)
    if m:
        book = m.group("book").strip()
        chapter = int(m.group("chapter"))
        start = int(m.group("start"))
        end = m.group("end")
        end_v = int(end) if end else start
        return ParsedReference(
            book=book,
            chapter=chapter,
            start_verse=start,
            end_verse=end_v,
        )

    # Try "John chapter 3 verse 16" / "verses 16 to 18"
    m = REFERENCE_WORDY_PATTERN.match(text)
    if m:
        book = m.group("book").strip()
        chapter = int(m.group("chapter"))
        start = int(m.group("start"))
        end = m.group("end")
        end_v = int(end) if end else start
        return ParsedReference(
            book=book,
            chapter=chapter,
            start_verse=start,
            end_verse=end_v,
        )

    return None
