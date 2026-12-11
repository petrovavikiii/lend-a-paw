"""The adoption_request table: people who want to adopt a dog."""

from ..db import get_db


def get_all():
    """Every adoption request, newest first."""
    db = get_db()
    return db.execute(
        "SELECT id, dog_id, name, phone, email FROM adoption_request ORDER BY id DESC"
    ).fetchall()


def create(dog_id, name, phone, email):
    """Save one adoption request and return its new id."""
    db = get_db()
    cursor = db.execute(
        "INSERT INTO adoption_request (dog_id, name, phone, email) VALUES (?, ?, ?, ?)",
        (dog_id, name, phone, email),
    )
    db.commit()
    return cursor.lastrowid
