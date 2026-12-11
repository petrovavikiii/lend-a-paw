"""The dog_tag table: personality types and traits, several per dog."""

from ..db import get_db


def get_all():
    """Every personality and trait for every dog, oldest first."""
    db = get_db()
    return db.execute(
        "SELECT id, dog_id, kind, value FROM dog_tag ORDER BY id"
    ).fetchall()


def get_by_dog(dog_id):
    """Every personality and trait of one dog."""
    db = get_db()
    return db.execute(
        "SELECT id, dog_id, kind, value FROM dog_tag WHERE dog_id = ? ORDER BY id",
        (dog_id,),
    ).fetchall()


def create(dog_id, kind, value):
    """Add one personality or trait to a dog and return its new id."""
    db = get_db()
    cursor = db.execute(
        "INSERT INTO dog_tag (dog_id, kind, value) VALUES (?, ?, ?)",
        (dog_id, kind, value),
    )
    db.commit()
    return cursor.lastrowid
