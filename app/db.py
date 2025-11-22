import sqlite3
from typing import Optional, List, Dict

from .config import DB_PATH
from .bible_books import book_to_id, id_to_pretty_name


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def get_verse(book: str, chapter: int, verse: int) -> Optional[Dict]:
    book_id = book_to_id(book)
    if book_id is None:
        return None

    conn = get_connection()
    try:
        sql = """
        SELECT book, chapter, verse, text
        FROM verses
        WHERE book = ?
          AND chapter = ?
          AND verse = ?
        """
        row = conn.execute(sql, (book_id, chapter, verse)).fetchone()
        if not row:
            return None

        pretty_book = id_to_pretty_name(row["book"])

        return {
            "book_id": row["book"],
            "book": pretty_book,
            "chapter": row["chapter"],
            "verse": row["verse"],
            "text": row["text"],
        }
    finally:
        conn.close()


def get_verses_range(
    book: str,
    chapter: int,
    start_verse: int,
    end_verse: int,
) -> List[Dict]:
    book_id = book_to_id(book)
    if book_id is None:
        return []

    conn = get_connection()
    try:
        sql = """
        SELECT book, chapter, verse, text
        FROM verses
        WHERE book = ?
          AND chapter = ?
          AND verse BETWEEN ? AND ?
        ORDER BY verse
        """
        rows = conn.execute(
            sql, (book_id, chapter, start_verse, end_verse)
        ).fetchall()

        results: List[Dict] = []
        for row in rows:
            pretty_book = id_to_pretty_name(row["book"])
            results.append(
                {
                    "book_id": row["book"],
                    "book": pretty_book,
                    "chapter": row["chapter"],
                    "verse": row["verse"],
                    "text": row["text"],
                }
            )
        return results
    finally:
        conn.close()
