from flask import Blueprint, render_template

bp = Blueprint("home", __name__)


@bp.route("/")
def index():
    """The home page: introduce the shelter and its cause."""
    return render_template("home/index.html")
