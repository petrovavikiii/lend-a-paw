"""The staff table: people who look after the shelter's dogs online."""

from ..db import get_db


def get_all():
    """Every staff account, oldest first (no passwords)."""
    db = get_db()
    return db.execute("SELECT id, email, is_owner FROM staff ORDER BY id").fetchall()


def get_by_id(staff_id):
    """One staff account, or None if no account has that id."""
    db = get_db()
    return db.execute(
        "SELECT id, email, password_hash, is_owner FROM staff WHERE id = ?",
        (staff_id,),
    ).fetchone()


def get_by_email(email):
    """One staff account by email, or None if nobody uses that email."""
    db = get_db()
    return db.execute(
        "SELECT id, email, password_hash, is_owner FROM staff WHERE email = ?",
        (email,),
    ).fetchone()


def create(email, password_hash, is_owner=False):
    """Add a staff account and return its new id."""
    db = get_db()
    cursor = db.execute(
        "INSERT INTO staff (email, password_hash, is_owner) VALUES (?, ?, ?)",
        (email, password_hash, int(is_owner)),
    )
    db.commit()
    return cursor.lastrowid
