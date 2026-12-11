from flask import Blueprint, render_template

from ..models import dog_tags, dogs

bp = Blueprint("dogs", __name__, url_prefix="/dogs")


@bp.route("/")
def index():
    """The dogs page: every dog in our care, with its details."""
    tags_by_dog = {}
    for tag in dog_tags.get_all():
        tags = tags_by_dog.setdefault(tag["dog_id"], {"personality": [], "trait": []})
        tags[tag["kind"]].append(tag["value"])

    all_dogs = []
    for row in dogs.get_all():
        tags = tags_by_dog.get(row["id"], {"personality": [], "trait": []})
        years = row["age_years"]
        all_dogs.append(
            {
                "name": row["name"],
                "age_text": f"{years} year old" if years == 1 else f"{years} years old",
                "size": row["size"],
                "photo": row["photo"],
                "available": row["available"],
                "personality": tags["personality"],
                "traits": tags["trait"],
            }
        )

    return render_template("dogs/index.html", dogs=all_dogs)
