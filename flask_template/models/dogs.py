"""The dog table: the dogs waiting in the shelter."""

from ..db import get_db

SIZES = ("Small", "Medium", "Large")

_SEARCH_SQL = """
    SELECT id, name, age_years, size, photo, available, story
    FROM dog
    WHERE (? IS NULL OR size = ?)
      AND (? IS NULL OR age_years >= ?)
      AND (? IS NULL OR age_years <= ?)
      AND (
          ? IS NULL
          OR EXISTS (
              SELECT 1 FROM dog_tag
              WHERE dog_tag.dog_id = dog.id
                AND dog_tag.kind = 'personality'
                AND dog_tag.value = ?
          )
      )
    ORDER BY name COLLATE NOCASE
"""


def get_all(personality=None, size=None, min_age=None, max_age=None):
    """Every dog matching the chosen filters; every filter is optional."""
    db = get_db()
    return db.execute(
        _SEARCH_SQL,
        (size, size, min_age, min_age, max_age, max_age, personality, personality),
    ).fetchall()


def get_by_id(dog_id):
    """One dog, or None if no dog has that id."""
    db = get_db()
    return db.execute(
        "SELECT id, name, age_years, size, photo, available, story"
        " FROM dog WHERE id = ?",
        (dog_id,),
    ).fetchone()


def create(name, age_years, size, photo="", available=True, story=""):
    """Add a dog and return its new id."""
    db = get_db()
    cursor = db.execute(
        "INSERT INTO dog (name, age_years, size, photo, available, story)"
        " VALUES (?, ?, ?, ?, ?, ?)",
        (name, age_years, size, photo, int(available), story),
    )
    db.commit()
    return cursor.lastrowid


def update(dog_id, name, age_years, size, photo, story=""):
    """Change a dog's name, age, size, photo and story."""
    db = get_db()
    db.execute(
        "UPDATE dog SET name = ?, age_years = ?, size = ?, photo = ?, story = ?"
        " WHERE id = ?",
        (name, age_years, size, photo, story, dog_id),
    )
    db.commit()


def set_available(dog_id, available):
    """Mark a dog as adopted (False) or available for adoption again (True)."""
    db = get_db()
    db.execute(
        "UPDATE dog SET available = ? WHERE id = ?",
        (int(available), dog_id),
    )
    db.commit()
