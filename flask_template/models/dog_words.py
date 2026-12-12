"""The dog_word table: Bulgarian words for personality types and traits."""

from ..db import get_db


def get_all():
    """Every saved word, A to Z by its English spelling."""
    db = get_db()
    return db.execute(
        "SELECT id, english, bulgarian FROM dog_word ORDER BY english COLLATE NOCASE"
    ).fetchall()


def get_map():
    """A dictionary from the English word to its Bulgarian translation."""
    db = get_db()
    rows = db.execute("SELECT english, bulgarian FROM dog_word").fetchall()
    return {row["english"].lower(): row["bulgarian"] for row in rows}


def upsert(english, bulgarian):
    """Add a word, or change the Bulgarian of a word that already exists."""
    db = get_db()
    db.execute(
        "INSERT INTO dog_word (english, bulgarian) VALUES (?, ?)"
        " ON CONFLICT(english) DO UPDATE SET bulgarian = excluded.bulgarian",
        (english, bulgarian),
    )
    db.commit()
