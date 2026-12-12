from flask import Blueprint, redirect, request, session, url_for

from ..translations import LANGUAGES

bp = Blueprint("language", __name__)


@bp.route("/language/<language>")
def switch(language):
    """Remember the visitor's language and return to the page they were on."""
    if language not in LANGUAGES:
        return redirect(url_for("home.index"))

    session["lang"] = language
    session.permanent = True

    target = request.referrer
    if not target or not target.startswith(request.host_url):
        target = url_for("home.index")
    return redirect(target)
