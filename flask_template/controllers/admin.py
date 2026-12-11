from flask import (
    Blueprint,
    abort,
    flash,
    g,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from werkzeug.security import check_password_hash, generate_password_hash

from ..models import staff

bp = Blueprint("admin", __name__, url_prefix="/admin")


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
