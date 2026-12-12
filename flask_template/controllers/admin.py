import os
from urllib.parse import quote
from uuid import uuid4

from flask import (
    Blueprint,
    abort,
    current_app,
    flash,
    g,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

from ..models import adoption_requests, dog_tags, dog_words, dogs, staff
from ..translations import LANGUAGES, get_language, translate

bp = Blueprint("admin", __name__, url_prefix="/admin")

ALLOWED_PHOTO_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}


def _clear_session_keeping_language():
    """Sign out safely without losing the visitor's chosen language."""
    language = session.get("lang")
    session.clear()
    if language in LANGUAGES:
        session["lang"] = language
        session.permanent = True


def _tag_values(raw):
    """Turn "Playful, Gentle" into ["Playful", "Gentle"]."""
    return [value.strip() for value in raw.split(",") if value.strip()]


def _mailto_link(email, subject, body):
    """A link that opens the staff member's email app with everything filled in."""
    return (
        f"mailto:{quote(email)}"
        f"?subject={quote(subject, safe='')}"
        f"&body={quote(body, safe='')}"
    )


def _save_photo(upload):
    """Save an uploaded photo and return its path in static/.

    Returns "" when no photo was chosen and None when the file is not a picture.
    """
    if upload is None or not upload.filename:
        return ""

    extension = os.path.splitext(upload.filename)[1].lower()
    if extension not in ALLOWED_PHOTO_EXTENSIONS:
        return None

    filename = f"{uuid4().hex}{extension}"
    folder = current_app.config["UPLOAD_FOLDER"]
    os.makedirs(folder, exist_ok=True)
    upload.save(os.path.join(folder, filename))
    return f"img/uploads/{filename}"


def _dog_form_fields():
    """Read and tidy the dog form; returns (values, is_valid)."""
    values = {
        "name": request.form.get("name", "").strip(),
        "age_text": request.form.get("age", "").strip(),
        "size": request.form.get("size", "").strip(),
        "personality": _tag_values(request.form.get("personality", "")),
        "traits": _tag_values(request.form.get("traits", "")),
        "story": request.form.get("story", "").strip(),
    }
    is_valid = (
        bool(values["name"])
        and values["age_text"].isdigit()
        and values["size"] in dogs.SIZES
    )
    return values, is_valid


@bp.before_request
def load_signed_in_staff():
    """Remember the signed-in staff member and lock the rest of the area."""
    staff_id = session.get("staff_id")
    g.signed_in = staff.get_by_id(staff_id) if staff_id else None

    if g.signed_in is None and request.endpoint != "admin.login":
        return redirect(url_for("admin.login"))


@bp.route("/login", methods=("GET", "POST"))
def login():
    """Sign a staff member in with their email and password."""
    if g.signed_in is not None:
        return redirect(url_for("admin.home"))

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        account = staff.get_by_email(email)

        if account is None or not check_password_hash(
            account["password_hash"], password
        ):
            flash(translate("admin.bad_login"))
            return redirect(url_for("admin.login"))

        _clear_session_keeping_language()
        session["staff_id"] = account["id"]
        return redirect(url_for("admin.home"))

    return render_template("admin/login.html")


@bp.route("/logout", methods=("POST",))
def logout():
    """Sign the staff member out."""
    _clear_session_keeping_language()
    flash(translate("admin.signed_out"))
    return redirect(url_for("admin.login"))


@bp.route("/")
def home():
    """The admin home page, for signed-in staff only."""
    return render_template(
        "admin/home.html",
        current_email=g.signed_in["email"],
        is_owner=g.signed_in["is_owner"],
        staff_accounts=staff.get_all(),
    )


@bp.route("/requests")
def requests_list():
    """Every adoption request, with the dog each person asked about."""
    return render_template(
        "admin/requests.html", requests=adoption_requests.get_all_with_dogs()
    )


@bp.route("/requests/<int:request_id>", methods=("GET", "POST"))
def request_detail(request_id):
    """Read one adoption request and write (or update) a reply."""
    request_row = adoption_requests.get_by_id(request_id)
    if request_row is None:
        abort(404)

    suggested_subject = translate(
        "admin.reply_suggested_subject", dog=request_row["dog_name"]
    )
    suggested_body = translate(
        "admin.reply_suggested_body",
        name=request_row["name"],
        dog=request_row["dog_name"],
    )

    if request.method == "POST":
        subject = request.form.get("subject", "").strip()
        body = request.form.get("body", "").strip()

        if not subject or not body:
            flash(translate("admin.reply_invalid"))
            return redirect(url_for("admin.request_detail", request_id=request_id))

        adoption_requests.save_reply(request_id, subject, body)
        flash(translate("admin.reply_saved", name=request_row["name"]))
        return redirect(url_for("admin.request_detail", request_id=request_id))

    replied = request_row["replied"] or 0
    mailto_link = None
    if replied:
        mailto_link = _mailto_link(
            request_row["email"],
            request_row["reply_subject"] or suggested_subject,
            request_row["reply_body"] or suggested_body,
        )

    return render_template(
        "admin/request.html",
        adoption_request={
            "id": request_row["id"],
            "name": request_row["name"],
            "phone": request_row["phone"],
            "email": request_row["email"],
            "dog_name": request_row["dog_name"],
            "replied": replied,
        },
        subject=request_row["reply_subject"] or suggested_subject,
        body=request_row["reply_body"] or suggested_body,
        mailto_link=mailto_link,
    )


@bp.route("/staff", methods=("GET", "POST"))
def add_staff():
    """Let the owner create an account for a colleague."""
    if not g.signed_in["is_owner"]:
        abort(403)

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not email or "@" not in email or len(password) < 8:
            flash(translate("admin.staff_invalid"))
            return redirect(url_for("admin.add_staff"))

        if staff.get_by_email(email) is not None:
            flash(translate("admin.staff_exists"))
            return redirect(url_for("admin.add_staff"))

        staff.create(email, generate_password_hash(password))
        flash(translate("admin.staff_created", email=email))
        return redirect(url_for("admin.home"))

    return render_template("admin/add_staff.html")


@bp.route("/words", methods=("GET", "POST"))
def words():
    """The Bulgarian words for personality types and traits, all in one place."""
    if request.method == "POST":
        english = request.form.get("english", "").strip()
        bulgarian = request.form.get("bulgarian", "").strip()

        if not english or not bulgarian:
            flash(translate("admin.word_invalid"))
            return redirect(url_for("admin.words"))

        dog_words.upsert(english, bulgarian)
        flash(translate("admin.word_saved", english=english, bulgarian=bulgarian))
        return redirect(url_for("admin.words"))

    return render_template("admin/words.html", words=dog_words.get_all())


@bp.route("/dogs")
def dogs_list():
    """List every dog, with a way to edit it or change its availability."""
    word_map = dog_words.get_map()
    language = get_language()

    tags_by_dog = {}
    for tag in dog_tags.get_all():
        tags = tags_by_dog.setdefault(tag["dog_id"], {"personality": [], "trait": []})
        tags[tag["kind"]].append(tag["value"])

    def word(value):
        if language == "bg":
            return word_map.get(value.lower(), value)
        return value

    dog_list = []
    for row in dogs.get_all():
        tags = tags_by_dog.get(row["id"], {"personality": [], "trait": []})
        dog_list.append(
            {
                "id": row["id"],
                "name": row["name"],
                "size": row["size"],
                "available": row["available"],
                "personality": [word(value) for value in tags["personality"]],
                "traits": [word(value) for value in tags["trait"]],
            }
        )

    return render_template("admin/dogs.html", dogs=dog_list)


@bp.route("/dogs/add", methods=("GET", "POST"))
def add_dog():
    """Let signed-in staff add a dog to the public dogs page."""
    if request.method == "POST":
        values, is_valid = _dog_form_fields()
        if not is_valid:
            flash(translate("admin.dog_invalid"))
            return redirect(url_for("admin.add_dog"))

        photo_path = _save_photo(request.files.get("photo"))
        if photo_path is None:
            flash(translate("admin.photo_invalid"))
            return redirect(url_for("admin.add_dog"))

        dog_id = dogs.create(
            values["name"],
            int(values["age_text"]),
            values["size"],
            photo_path,
            story=values["story"],
        )
        for value in values["personality"]:
            dog_tags.create(dog_id, "personality", value)
        for value in values["traits"]:
            dog_tags.create(dog_id, "trait", value)

        flash(translate("admin.dog_added", name=values["name"]))
        return redirect(url_for("dogs.index"))

    return render_template("admin/add_dog.html", sizes=dogs.SIZES)


@bp.route("/dogs/<int:dog_id>/edit", methods=("GET", "POST"))
def edit_dog(dog_id):
    """Change a dog's details, including its personality and traits."""
    row = dogs.get_by_id(dog_id)
    if row is None:
        abort(404)

    tags = dog_tags.get_by_dog(dog_id)
    personality = [tag["value"] for tag in tags if tag["kind"] == "personality"]
    traits = [tag["value"] for tag in tags if tag["kind"] == "trait"]

    if request.method == "POST":
        values, is_valid = _dog_form_fields()
        if not is_valid:
            flash(translate("admin.dog_invalid"))
            return redirect(url_for("admin.edit_dog", dog_id=dog_id))

        photo_path = _save_photo(request.files.get("photo"))
        if photo_path is None:
            flash(translate("admin.photo_invalid"))
            return redirect(url_for("admin.edit_dog", dog_id=dog_id))
        if not photo_path:
            photo_path = row["photo"]

        dogs.update(
            dog_id,
            values["name"],
            int(values["age_text"]),
            values["size"],
            photo_path,
            values["story"],
        )
        dog_tags.delete_for_dog(dog_id)
        for value in values["personality"]:
            dog_tags.create(dog_id, "personality", value)
        for value in values["traits"]:
            dog_tags.create(dog_id, "trait", value)

        flash(translate("admin.dog_saved", name=values["name"]))
        return redirect(url_for("admin.dogs_list"))

    return render_template(
        "admin/edit_dog.html",
        dog={
            "id": row["id"],
            "name": row["name"],
            "age": row["age_years"],
            "size": row["size"],
            "photo": row["photo"],
            "story": row["story"] or "",
        },
        personality=", ".join(personality),
        traits=", ".join(traits),
        sizes=dogs.SIZES,
    )


@bp.route("/dogs/<int:dog_id>/availability", methods=("POST",))
def toggle_availability(dog_id):
    """Take a dog off the adoption list, or put it back on it."""
    row = dogs.get_by_id(dog_id)
    if row is None:
        abort(404)

    dogs.set_available(dog_id, not row["available"])
    if row["available"]:
        flash(translate("admin.dog_adopted", name=row["name"]))
    else:
        flash(translate("admin.dog_available", name=row["name"]))
    return redirect(url_for("admin.dogs_list"))
