from flask import Blueprint, render_template, request

from ..models import dog_tags, dogs

bp = Blueprint("dogs", __name__, url_prefix="/dogs")

AGE_GROUPS = {
    "up-to-2": (None, 2),
    "3-to-5": (3, 5),
    "6-plus": (6, None),
}

AGE_OPTIONS = (
    ("up-to-2", "Up to 2 years"),
    ("3-to-5", "3 to 5 years"),
    ("6-plus", "6 years or more"),
)

EMPTY_TAGS = {"personality": [], "trait": []}


@bp.route("/")
def index():
    """The dogs page: every dog, narrowed by the visitor's filters."""
    personality_options = dog_tags.get_personality_values()
    personality = request.args.get("personality", "").strip()
    size = request.args.get("size", "").strip()
    age = request.args.get("age", "").strip()

    if personality not in personality_options:
        personality = ""
    if size not in dogs.SIZES:
        size = ""
    min_age, max_age = AGE_GROUPS.get(age, (None, None))
    if min_age is None and max_age is None:
        age = ""

    tags_by_dog = {}
    for tag in dog_tags.get_all():
        tags = tags_by_dog.setdefault(tag["dog_id"], {"personality": [], "trait": []})
        tags[tag["kind"]].append(tag["value"])

    all_dogs = []
    for row in dogs.get_all(
        personality=personality or None,
        size=size or None,
        min_age=min_age,
        max_age=max_age,
    ):
        tags = tags_by_dog.get(row["id"], EMPTY_TAGS)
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

    return render_template(
        "dogs/index.html",
        dogs=all_dogs,
        personality_options=personality_options,
        size_options=dogs.SIZES,
        age_options=AGE_OPTIONS,
        selected={"personality": personality, "size": size, "age": age},
        filters_active=bool(personality or size or age),
    )
