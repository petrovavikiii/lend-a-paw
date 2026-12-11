from flask import (
    Blueprint,
    abort,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from ..models import adoption_requests, dog_tags, dogs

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


def _dog_view(row, tags=None):
    """Plain data for a template: one dog and its tags."""
    tags = tags or EMPTY_TAGS
    years = row["age_years"]
    return {
        "id": row["id"],
        "name": row["name"],
        "age_text": f"{years} year old" if years == 1 else f"{years} years old",
        "size": row["size"],
        "photo": row["photo"],
        "available": row["available"],
        "story": row["story"] or "",
        "personality": tags["personality"],
        "traits": tags["trait"],
    }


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
        all_dogs.append(_dog_view(row, tags))

    return render_template(
        "dogs/index.html",
        dogs=all_dogs,
        personality_options=personality_options,
        size_options=dogs.SIZES,
        age_options=AGE_OPTIONS,
        selected={"personality": personality, "size": size, "age": age},
        filters_active=bool(personality or size or age),
    )


@bp.route("/<int:dog_id>")
def show(dog_id):
    """One dog's page, with a bigger photo and everything about it."""
    row = dogs.get_by_id(dog_id)
    if row is None:
        abort(404)

    dog = _dog_view(row)
    tags = dog_tags.get_by_dog(dog_id)
    dog["personality"] = [tag["value"] for tag in tags if tag["kind"] == "personality"]
    dog["traits"] = [tag["value"] for tag in tags if tag["kind"] == "trait"]

    return render_template("dogs/show.html", dog=dog)


@bp.route("/<int:dog_id>/adopt", methods=("GET", "POST"))
def adopt(dog_id):
    """Show the adoption form for one dog, then save the request."""
    row = dogs.get_by_id(dog_id)
    if row is None:
        abort(404)

    dog = _dog_view(row)

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()

        if not name or not phone or not email or "@" not in email:
            flash("Please fill in your name, a phone number and a valid email.")
            return redirect(url_for("dogs.adopt", dog_id=dog_id))

        adoption_requests.create(dog_id, name, phone, email)
        flash(f"Thank you! Your request to adopt {dog['name']} has been sent.")
        return redirect(url_for("dogs.index"))

    return render_template("dogs/adopt.html", dog=dog)
