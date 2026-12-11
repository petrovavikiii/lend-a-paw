"""The dog table: the dogs waiting in the shelter."""

from ..db import get_db

SIZES = ("Small", "Medium", "Large")


def get_all():
    """Every dog, in alphabetical order."""
    db = get_db()
    return db.execute(
        "SELECT id, name, age_years, size, photo, available"
        " FROM dog ORDER BY name COLLATE NOCASE"
    ).fetchall()


def get_by_id(dog_id):
    """One dog, or None if no dog has that id."""
    db = get_db()
    return db.execute(
        "SELECT id, name, age_years, size, photo, available FROM dog WHERE id = ?",
        (dog_id,),
    ).fetchone()


def create(name, age_years, size, photo="", available=True):
    """Add a dog and return its new id."""
    db = get_db()
    cursor = db.execute(
        "INSERT INTO dog (name, age_years, size, photo, available)"
        " VALUES (?, ?, ?, ?, ?)",
        (name, age_years, size, photo, int(available)),
    )
    db.commit()
    return cursor.lastrowid
