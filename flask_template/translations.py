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
        "dogs.title": "Dogs",
        "dogs.heading": "Meet our dogs",
        "dogs.intro": (
            "Every dog here is waiting for the right person. Take your time, read "
            "what makes each one special, and see who feels like a good match."
        ),
        "dogs.personality": "Personality",
        "dogs.traits": "Traits",
        "dogs.size": "Size",
        "dogs.age": "Age",
        "dogs.any_personality": "Any personality",
        "dogs.any_size": "Any size",
        "dogs.any_age": "Any age",
        "dogs.age_up_to_2": "Up to 2 years",
        "dogs.age_3_to_5": "3 to 5 years",
        "dogs.age_6_plus": "6 years or more",
        "dogs.show": "Show dogs",
        "dogs.clear": "Clear",
        "dogs.count_one": "{count} dog in our care.",
        "dogs.count_many": "{count} dogs in our care.",
        "dogs.match_one": "{count} dog matches your choices.",
        "dogs.match_many": "{count} dogs match your choices.",
        "dogs.photo_alt": "Photo of {name}",
        "dogs.age_one": "{years} year old",
        "dogs.age_many": "{years} years old",
        "dogs.size_small": "Small",
        "dogs.size_medium": "Medium",
        "dogs.size_large": "Large",
        "dogs.available": "Available for adoption",
        "dogs.adopted": "Already has a home",
        "dogs.ask_to_adopt": "Ask to adopt",
        "dogs.ask_to_adopt_name": "Ask to adopt {name}",
        "dogs.all_dogs": "All dogs",
        "dogs.about": "About {name}",
        "dogs.empty_filtered": (
            "No dogs match those choices. Try choosing fewer filters."
        ),
        "dogs.empty": (
            "No dogs are looking for a home right now. Please check back soon."
        ),
        "adopt.back": "Back to all dogs",
        "adopt.intro": (
            "{name} is {age} and {size} in size. Tell us how to reach you and we "
            "will get in touch to arrange a meeting."
        ),
        "adopt.name": "Your name",
        "adopt.phone": "Phone",
        "adopt.email": "Email",
        "adopt.send": "Send request",
        "adopt.invalid": (
            "Please fill in your name, a phone number and a valid email."
        ),
        "adopt.thanks": "Thank you! Your request to adopt {name} has been sent.",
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
        "dogs.title": "Кучета",
        "dogs.heading": "Нашите кучета",
        "dogs.intro": (
            "Всяко куче тук чака точния човек. Отделете време, прочетете какво "
            "прави всяко от тях специално и вижте кое ви се струва подходящо."
        ),
        "dogs.personality": "Характер",
        "dogs.traits": "Особености",
        "dogs.size": "Размер",
        "dogs.age": "Възраст",
        "dogs.any_personality": "Всеки характер",
        "dogs.any_size": "Всеки размер",
        "dogs.any_age": "Всяка възраст",
        "dogs.age_up_to_2": "До 2 години",
        "dogs.age_3_to_5": "От 3 до 5 години",
        "dogs.age_6_plus": "6 години или повече",
        "dogs.show": "Покажи кучетата",
        "dogs.clear": "Изчисти",
        "dogs.count_one": "В грижите ни е {count} куче.",
        "dogs.count_many": "В грижите ни има {count} кучета.",
        "dogs.match_one": "{count} куче отговаря на избора ви.",
        "dogs.match_many": "{count} кучета отговарят на избора ви.",
        "dogs.photo_alt": "Снимка на {name}",
        "dogs.age_one": "{years} година",
        "dogs.age_many": "{years} години",
        "dogs.size_small": "Малко",
        "dogs.size_medium": "Средно",
        "dogs.size_large": "Голямо",
        "dogs.available": "Свободно за осиновяване",
        "dogs.adopted": "Вече има дом",
        "dogs.ask_to_adopt": "Заяви осиновяване",
        "dogs.ask_to_adopt_name": "Заяви осиновяване на {name}",
        "dogs.all_dogs": "Всички кучета",
        "dogs.about": "За {name}",
        "dogs.empty_filtered": (
            "Няма кучета, които да отговарят на този избор. Опитайте с по-малко филтри."
        ),
        "dogs.empty": (
            "В момента няма кучета, които търсят дом. Проверете отново скоро."
        ),
        "adopt.back": "Обратно към всички кучета",
        "adopt.intro": (
            "{name} е на {age} и е {size} по размер. Разкажете ни как да се "
            "свържем с вас и ще се свържем, за да уредим среща."
        ),
        "adopt.name": "Вашето име",
        "adopt.phone": "Телефон",
        "adopt.email": "Имейл",
        "adopt.send": "Изпрати заявка",
        "adopt.invalid": "Моля, попълнете името си, телефонен номер и валиден имейл.",
        "adopt.thanks": (
            "Благодарим ви! Заявката ви за осиновяване на {name} е изпратена."
        ),
    },
}


def get_language():
    """The language chosen with the toggle, or the browser's best match."""
    language = session.get("lang")
    if language in LANGUAGES:
        return language
    return request.accept_languages.best_match(LANGUAGES) or DEFAULT_LANGUAGE


def translate(key, **values):
    """The words for one key in the current language, with any values filled in."""
    text = TEXTS[get_language()].get(key, TEXTS[DEFAULT_LANGUAGE].get(key, key))
    return text.format(**values) if values else text


def init_app(app):
    """Make t() and the current language available in every template."""

    @app.context_processor
    def inject_language():
        return {
            "t": translate,
            "current_language": get_language(),
            "languages": LANGUAGES,
        }
