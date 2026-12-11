"""The words shown in each language, and the helper that picks one."""

from flask import request, session

LANGUAGES = ("en", "bg")
DEFAULT_LANGUAGE = "en"

TEXTS = {
    "en": {
        "nav.main": "Main",
        "nav.dogs": "Dogs",
        "nav.language": "Language",
        "language.en": "English",
        "language.bg": "Български",
        "home.title": "Home",
        "home.lede": (
            "A dog shelter with one simple goal: every dog finds the person who "
            "is right for it."
        ),
        "home.who_heading": "Who we are",
        "home.who_body": (
            "Lend a Paw is a small dog shelter. Many of the dogs who come to us "
            "have been lost, left behind, or have simply never had a family of "
            "their own. We give them a safe place, the care they need, and a "
            "real chance to start again."
        ),
        "home.what_heading": "What we do",
        "home.what_1": "We take dogs in when they have nowhere else to go.",
        "home.what_2": (
            "We look after them: food, warmth, health, and a lot of patience."
        ),
        "home.what_3": (
            "We get to know each dog — its personality, size and age — so we can "
            "help people find a dog whose life fits theirs."
        ),
        "home.why_heading": "Why it matters",
        "home.why_body": (
            "A dog is not a prize to be won, but a friend to be understood. That "
            "is why we take our time with every match. The right home is one "
            "where both the person and the dog can be happy for years, not just "
            "for a first hello."
        ),
        "home.how_heading": "How adopting works",
        "home.how_1": (
            "Look through the dogs in our care and read what makes each one special."
        ),
        "home.how_2": "When a dog feels like a match, send us an adoption request.",
        "home.how_3": (
            "We get in touch to arrange a meeting and see if it is a good fit."
        ),
    },
    "bg": {
        "nav.main": "Основно",
        "nav.dogs": "Кучета",
        "nav.language": "Език",
        "language.en": "English",
        "language.bg": "Български",
        "home.title": "Начало",
        "home.lede": (
            "Приют за кучета с една проста цел: всяко куче да намери човека, "
            "който е точно за него."
        ),
        "home.who_heading": "Кои сме ние",
        "home.who_body": (
            "Lend a Paw е малък приют за кучета. Много от кучетата, които идват "
            "при нас, са били изгубени, изоставени или просто никога не са "
            "имали свое семейство. Даваме им сигурно място, нужните грижи и "
            "истински шанс да започнат отначало."
        ),
        "home.what_heading": "Какво правим",
        "home.what_1": "Приемаме кучета, когато няма къде другаде да отидат.",
        "home.what_2": ("Грижим се за тях: храна, топлина, здраве и много търпение."),
        "home.what_3": (
            "Опознаваме всяко куче — характера, размера и възрастта му — за да "
            "помогнем на хората да намерят куче, което пасва на живота им."
        ),
        "home.why_heading": "Защо е важно",
        "home.why_body": (
            "Кучето не е награда за печелене, а приятел, когото трябва да "
            "разберем. Затова отделяме време за всяка среща. Правилният дом е "
            "този, в който и човекът, и кучето ще бъдат щастливи с години, а не "
            "само при първото запознанство."
        ),
        "home.how_heading": "Как протича осиновяването",
        "home.how_1": (
            "Разгледайте кучетата, за които се грижим, и прочетете какво прави "
            "всяко от тях специално."
        ),
        "home.how_2": (
            "Когато някое куче ви се стори подходящо, изпратете ни заявка за "
            "осиновяване."
        ),
        "home.how_3": (
            "Ще се свържем с вас, за да уредим среща и да видим дали си подхождате."
        ),
    },
}


def get_language():
    """The language chosen with the toggle, or the browser's best match."""
    language = session.get("lang")
    if language in LANGUAGES:
        return language
    return request.accept_languages.best_match(LANGUAGES) or DEFAULT_LANGUAGE


def translate(key):
    """The words for one key in the current language."""
    return TEXTS[get_language()].get(key, TEXTS[DEFAULT_LANGUAGE].get(key, key))


def init_app(app):
    """Make t() and the current language available in every template."""

    @app.context_processor
    def inject_language():
        return {
            "t": translate,
            "current_language": get_language(),
            "languages": LANGUAGES,
        }
