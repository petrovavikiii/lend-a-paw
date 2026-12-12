from flask import (
    Blueprint,
    abort,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)

from ..models import adoption_requests, dog_tags, dog_words, dogs
from ..translations import get_language, translate
from ..translit import to_cyrillic

bp = Blueprint("dogs", __name__, url_prefix="/dogs")

AGE_GROUPS = {
    "up-to-2": (None, 2),
    "3-to-5": (3, 5),
    "6-plus": (6, None),
}

AGE_OPTIONS = ("up-to-2", "3-to-5", "6-plus")

EMPTY_TAGS = {"personality": [], "trait": []}


def _dog_view(row, tags=None, word_map=None, language=None):
    """Plain data for a template: one dog and its tags."""
    tags = tags or EMPTY_TAGS
    word_map = word_map or {}
    language = language or get_language()
    years = row["age_years"]
    age_key = "dogs.age_one" if years == 1 else "dogs.age_many"

    def word(value):
        """The tag in the visitor's language, or the English word if unknown."""
        if language == "bg":
            return word_map.get(value.lower(), value)
        return value

    return {
        "id": row["id"],
        "name": row["name"],
        "name_text": to_cyrillic(row["name"]) if language == "bg" else row["name"],
        "age_text": translate(age_key, years=years),
        "size_text": translate(f"dogs.size_{row['size'].lower()}"),
        "photo": row["photo"],
        "available": row["available"],
        "story": row["story"] or "",
        "personality": [word(value) for value in tags["personality"]],
        "traits": [word(value) for value in tags["trait"]],
    }


@bp.route("/")
def index():
    """The dogs page: every dog, narrowed by the visitor's filters."""
    personality_values = dog_tags.get_personality_values()
    word_map = dog_words.get_map()
    language = get_language()
    personality = request.args.get("personality", "").strip()
    size = request.args.get("size", "").strip()
    age = request.args.get("age", "").strip()

    if personality not in personality_values:
        personality = ""
    if size not in dogs.SIZES:
        size = ""
    min_age, max_age = AGE_GROUPS.get(age, (None, None))
    if min_age is None and max_age is None:
        age = ""

    personality_options = [
        {
            "value": value,
            "label": word_map.get(value.lower(), value) if language == "bg" else value,
        }
        for value in personality_values
    ]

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
        all_dogs.append(_dog_view(row, tags, word_map, language))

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

    tags = {"personality": [], "trait": []}
    for tag in dog_tags.get_by_dog(dog_id):
        tags[tag["kind"]].append(tag["value"])

    dog = _dog_view(row, tags, dog_words.get_map(), get_language())

    return render_template("dogs/show.html", dog=dog)


@bp.route("/<int:dog_id>/adopt", methods=("GET", "POST"))
def adopt(dog_id):
    """Show the adoption form for one dog, then save the request."""
    row = dogs.get_by_id(dog_id)
    if row is None:
        abort(404)

    dog = _dog_view(row, word_map=dog_words.get_map(), language=get_language())

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()

        if not name or not phone or not email or "@" not in email:
            flash(translate("adopt.invalid"))
            return redirect(url_for("dogs.adopt", dog_id=dog_id))

        adoption_requests.create(dog_id, name, phone, email)
        flash(translate("adopt.thanks", name=dog["name_text"]))
        return redirect(url_for("dogs.index"))

    return render_template("dogs/adopt.html", dog=dog)
