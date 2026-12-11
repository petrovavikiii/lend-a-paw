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

from ..models import adoption_requests, dog_tags, dogs, staff

bp = Blueprint("admin", __name__, url_prefix="/admin")

ALLOWED_PHOTO_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}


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
            flash("That email and password do not match a staff account.")
            return redirect(url_for("admin.login"))

        session.clear()
        session["staff_id"] = account["id"]
        return redirect(url_for("admin.home"))

    return render_template("admin/login.html")


@bp.route("/logout", methods=("POST",))
def logout():
    """Sign the staff member out."""
    session.clear()
    flash("You are signed out.")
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


SUGGESTED_REPLY = (
    "Hello {name},\n\n"
    "Thank you for your interest in adopting {dog}. We would be happy to tell you "
    "more and arrange a meeting. When would be a good time for you?\n\n"
    "Best wishes,\nThe Lend a Paw team"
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

    suggested_subject = f"About {request_row['dog_name']} - Lend a Paw"
    suggested_body = SUGGESTED_REPLY.format(
        name=request_row["name"], dog=request_row["dog_name"]
    )

    if request.method == "POST":
        subject = request.form.get("subject", "").strip()
        body = request.form.get("body", "").strip()

        if not subject or not body:
            flash("Please fill in both the subject and the message.")
            return redirect(url_for("admin.request_detail", request_id=request_id))

        adoption_requests.save_reply(request_id, subject, body)
        flash(f"Reply saved for {request_row['name']}.")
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
            flash("Please use a valid email and a password of at least 8 characters.")
            return redirect(url_for("admin.add_staff"))

        if staff.get_by_email(email) is not None:
            flash("An account with that email already exists.")
            return redirect(url_for("admin.add_staff"))

        staff.create(email, generate_password_hash(password))
        flash(f"Account created for {email}.")
        return redirect(url_for("admin.home"))

    return render_template("admin/add_staff.html")


@bp.route("/dogs")
def dogs_list():
    """List every dog, with a way to edit it or change its availability."""
    dog_list = [
        {
            "id": row["id"],
            "name": row["name"],
            "size": row["size"],
            "available": row["available"],
        }
        for row in dogs.get_all()
    ]
    return render_template("admin/dogs.html", dogs=dog_list)


@bp.route("/dogs/add", methods=("GET", "POST"))
def add_dog():
    """Let signed-in staff add a dog to the public dogs page."""
    if request.method == "POST":
        values, is_valid = _dog_form_fields()
        if not is_valid:
            flash("Please fill in the dog's name, a whole-number age and a size.")
            return redirect(url_for("admin.add_dog"))

        photo_path = _save_photo(request.files.get("photo"))
        if photo_path is None:
            flash("Please choose a JPG, PNG, GIF or WebP picture.")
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

        flash(f"{values['name']} was added to the dogs page.")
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
            flash("Please fill in the dog's name, a whole-number age and a size.")
            return redirect(url_for("admin.edit_dog", dog_id=dog_id))

        photo_path = _save_photo(request.files.get("photo"))
        if photo_path is None:
            flash("Please choose a JPG, PNG, GIF or WebP picture.")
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

        flash(f"{values['name']}'s details were saved.")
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
        flash(f"{row['name']} is now marked as adopted.")
    else:
        flash(f"{row['name']} is available for adoption again.")
    return redirect(url_for("admin.dogs_list"))
