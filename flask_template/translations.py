"""The words shown in each language, and the helper that picks one."""

from flask import request, session

LANGUAGES = ("en", "bg")
DEFAULT_LANGUAGE = "en"

TEXTS = {
    "en": {
        "nav.main": "Main",
        "nav.home": "Home",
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
        "admin.login_title": "Staff sign in",
        "admin.login_heading": "Staff sign in",
        "admin.login_intro": (
            "This area is for the shelter's staff. Sign in with your email and "
            "password."
        ),
        "admin.email": "Email",
        "admin.password": "Password",
        "admin.sign_in": "Sign in",
        "admin.bad_login": "That email and password do not match a staff account.",
        "admin.signed_out": "You are signed out.",
        "admin.home_title": "Shelter admin",
        "admin.home_heading": "Shelter admin",
        "admin.signed_in_as": "Signed in as",
        "admin.staff_accounts": "Staff accounts",
        "admin.owner": "owner",
        "admin.manage_dogs": "Manage dogs",
        "admin.add_dog": "Add a dog",
        "admin.adoption_requests": "Adoption requests",
        "admin.add_staff": "Add a staff account",
        "admin.sign_out": "Sign out",
        "admin.words": "Bulgarian words",
        "admin.words_title": "Bulgarian words",
        "admin.words_heading": "Bulgarian words",
        "admin.words_intro": (
            "These are the Bulgarian words for personality types and traits. "
            "Change one or add a new word, and the dogs pages use it straight away."
        ),
        "admin.word_english": "English word",
        "admin.word_bulgarian": "Bulgarian word",
        "admin.word_save": "Save",
        "admin.word_add_heading": "Add a word",
        "admin.word_add_button": "Add word",
        "admin.word_invalid": (
            "Please fill in both the English word and the Bulgarian word."
        ),
        "admin.word_saved": "Saved {english} → {bulgarian}.",
        "admin.no_words": "No words yet.",
        "admin.back_to_admin": "Back to admin",
        "admin.back_to_dogs": "Back to the dog list",
        "admin.back_to_requests": "Back to requests",
        "admin.dogs_title": "Manage dogs",
        "admin.dogs_heading": "Manage dogs",
        "admin.dogs_intro": (
            "Edit a dog's details, or mark a dog as adopted when it finds a home. "
            "The public Dogs page changes straight away."
        ),
        "admin.available": "Available",
        "admin.adopted": "Adopted",
        "admin.edit": "Edit",
        "admin.mark_adopted": "Mark as adopted",
        "admin.mark_available": "Mark as available",
        "admin.no_dogs": "No dogs yet.",
        "admin.add_first_dog": "Add the first one",
        "admin.add_dog_title": "Add a dog",
        "admin.add_dog_heading": "Add a dog",
        "admin.add_dog_intro": (
            "Fill in what you know about the dog. It will appear on the public "
            "Dogs page straight away."
        ),
        "admin.name": "Name",
        "admin.age": "Age in years",
        "admin.size": "Size",
        "admin.photo": "Photo",
        "admin.new_photo": "New photo",
        "admin.photo_hint": (
            "JPG, PNG, GIF or WebP. Without a photo the dog gets a friendly "
            "placeholder."
        ),
        "admin.photo_keep_hint": "Leave this empty to keep the current picture.",
        "admin.personality": "Personality types",
        "admin.traits": "Traits",
        "admin.comma_hint": "Separate them with commas.",
        "admin.personality_placeholder": "Playful, Gentle",
        "admin.traits_placeholder": "House-trained, Good with children",
        "admin.story": "Story",
        "admin.story_hint": ("A few friendly lines about this dog, shown on its page."),
        "admin.add_dog_button": "Add dog",
        "admin.save_changes": "Save changes",
        "admin.edit_title": "Edit {name}",
        "admin.edit_heading": "Edit {name}",
        "admin.current_photo_alt": "Current photo of {name}",
        "admin.add_staff_title": "Add a staff account",
        "admin.add_staff_heading": "Add a staff account",
        "admin.add_staff_intro": (
            "Create an account for a colleague. They will sign in with this email "
            "and password, and can then help look after the dogs."
        ),
        "admin.create_account": "Create account",
        "admin.requests_title": "Adoption requests",
        "admin.requests_heading": "Adoption requests",
        "admin.requests_intro": (
            "People who asked to adopt one of our dogs, newest first."
        ),
        "admin.wants_to_adopt": "wants to adopt",
        "admin.replied": "Replied",
        "admin.waiting": "Waiting",
        "admin.open_reply": "Open reply",
        "admin.write_reply": "Write a reply",
        "admin.no_requests": "No adoption requests yet.",
        "admin.request_title": "Reply to {name}",
        "admin.request_heading": "Reply to {name}",
        "admin.asked_about": "They asked about",
        "admin.subject": "Subject",
        "admin.message": "Message",
        "admin.reply_hint": (
            "This copy is saved with the request. You can open it in your email "
            "program below."
        ),
        "admin.update_reply": "Update reply",
        "admin.save_reply": "Save reply",
        "admin.send_email": "Send in email app",
        "admin.send_hint": (
            "This opens your own email program with the saved subject and message. "
            "Nothing is sent until you press send there."
        ),
        "admin.reply_invalid": "Please fill in both the subject and the message.",
        "admin.reply_saved": "Reply saved for {name}.",
        "admin.staff_invalid": (
            "Please use a valid email and a password of at least 8 characters."
        ),
        "admin.staff_exists": "An account with that email already exists.",
        "admin.staff_created": "Account created for {email}.",
        "admin.dog_invalid": (
            "Please fill in the dog's name, a whole-number age and a size."
        ),
        "admin.photo_invalid": "Please choose a JPG, PNG, GIF or WebP picture.",
        "admin.dog_added": "{name} was added to the dogs page.",
        "admin.dog_saved": "{name}'s details were saved.",
        "admin.dog_adopted": "{name} is now marked as adopted.",
        "admin.dog_available": "{name} is available for adoption again.",
        "admin.reply_suggested_subject": "About {dog} - Lend a Paw",
        "admin.reply_suggested_body": (
            "Hello {name},\n\n"
            "Thank you for your interest in adopting {dog}. We would be happy to "
            "tell you more and arrange a meeting. When would be a good time for "
            "you?\n\n"
            "Best wishes,\nThe Lend a Paw team"
        ),
    },
    "bg": {
        "nav.main": "Основно",
        "nav.home": "Начало",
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
        "admin.login_title": "Вход за екипа",
        "admin.login_heading": "Вход за екипа",
        "admin.login_intro": (
            "Тази част е за екипа на приюта. Влезте с имейла и паролата си."
        ),
        "admin.email": "Имейл",
        "admin.password": "Парола",
        "admin.sign_in": "Влез",
        "admin.bad_login": ("Този имейл и парола не съвпадат със служебен акаунт."),
        "admin.signed_out": "Излязохте от профила си.",
        "admin.home_title": "Админ панел",
        "admin.home_heading": "Админ панел",
        "admin.signed_in_as": "Влезли сте като",
        "admin.staff_accounts": "Служебни акаунти",
        "admin.owner": "собственик",
        "admin.manage_dogs": "Управление на кучетата",
        "admin.add_dog": "Добави куче",
        "admin.adoption_requests": "Заявки за осиновяване",
        "admin.add_staff": "Добави служебен акаунт",
        "admin.sign_out": "Изход",
        "admin.words": "Български думи",
        "admin.words_title": "Български думи",
        "admin.words_heading": "Български думи",
        "admin.words_intro": (
            "Това са българските думи за типовете характер и особеностите. "
            "Променете дума или добавете нова и страниците с кучетата ще я "
            "използват веднага."
        ),
        "admin.word_english": "Дума на английски",
        "admin.word_bulgarian": "Дума на български",
        "admin.word_save": "Запази",
        "admin.word_add_heading": "Добави дума",
        "admin.word_add_button": "Добави думата",
        "admin.word_invalid": (
            "Моля, попълнете и думата на английски, и думата на български."
        ),
        "admin.word_saved": "Запазихте {english} → {bulgarian}.",
        "admin.no_words": "Още няма думи.",
        "admin.back_to_admin": "Обратно към админа",
        "admin.back_to_dogs": "Обратно към списъка с кучета",
        "admin.back_to_requests": "Обратно към заявките",
        "admin.dogs_title": "Управление на кучетата",
        "admin.dogs_heading": "Управление на кучетата",
        "admin.dogs_intro": (
            "Редактирайте данните на куче или го отбележете като осиновено, "
            "когато намери дом. Публичната страница с кучетата се обновява "
            "веднага."
        ),
        "admin.available": "Свободно",
        "admin.adopted": "Осиновено",
        "admin.edit": "Редактирай",
        "admin.mark_adopted": "Отбележи като осиновено",
        "admin.mark_available": "Отбележи като свободно",
        "admin.no_dogs": "Още няма кучета.",
        "admin.add_first_dog": "Добавете първото",
        "admin.add_dog_title": "Добави куче",
        "admin.add_dog_heading": "Добави куче",
        "admin.add_dog_intro": (
            "Попълнете каквото знаете за кучето. То ще се появи веднага на "
            "публичната страница с кучетата."
        ),
        "admin.name": "Име",
        "admin.age": "Възраст в години",
        "admin.size": "Размер",
        "admin.photo": "Снимка",
        "admin.new_photo": "Нова снимка",
        "admin.photo_hint": (
            "JPG, PNG, GIF или WebP. Без снимка кучето получава приятелска "
            "картинка-заместител."
        ),
        "admin.photo_keep_hint": (
            "Оставете това празно, за да запазите текущата снимка."
        ),
        "admin.personality": "Типове характер",
        "admin.traits": "Особености",
        "admin.comma_hint": "Разделете ги със запетаи.",
        "admin.personality_placeholder": "Игриво, Нежно",
        "admin.traits_placeholder": "Обучено на тоалет, Добро с деца",
        "admin.story": "История",
        "admin.story_hint": (
            "Няколко приятелски реда за това куче, показани на неговата страница."
        ),
        "admin.add_dog_button": "Добави кучето",
        "admin.save_changes": "Запази промените",
        "admin.edit_title": "Редактирай {name}",
        "admin.edit_heading": "Редактирай {name}",
        "admin.current_photo_alt": "Текуща снимка на {name}",
        "admin.add_staff_title": "Добави служебен акаунт",
        "admin.add_staff_heading": "Добави служебен акаунт",
        "admin.add_staff_intro": (
            "Създайте акаунт за колега. Те ще влизат с този имейл и парола и ще "
            "могат да помагат с грижата за кучетата."
        ),
        "admin.create_account": "Създай акаунт",
        "admin.requests_title": "Заявки за осиновяване",
        "admin.requests_heading": "Заявки за осиновяване",
        "admin.requests_intro": (
            "Хора, които са поискали да осиновят куче от приюта, най-новите първи."
        ),
        "admin.wants_to_adopt": "иска да осинови",
        "admin.replied": "Отговорено",
        "admin.waiting": "Чака",
        "admin.open_reply": "Отвори отговора",
        "admin.write_reply": "Напиши отговор",
        "admin.no_requests": "Още няма заявки за осиновяване.",
        "admin.request_title": "Отговор до {name}",
        "admin.request_heading": "Отговор до {name}",
        "admin.asked_about": "Питаха за",
        "admin.subject": "Тема",
        "admin.message": "Съобщение",
        "admin.reply_hint": (
            "Това копие се запазва със заявката. Можете да го отворите в имейл "
            "програмата си по-долу."
        ),
        "admin.update_reply": "Обнови отговора",
        "admin.save_reply": "Запази отговора",
        "admin.send_email": "Изпрати в имейл приложението",
        "admin.send_hint": (
            "Това отваря вашата имейл програма със запазените тема и съобщение. "
            "Нищо не се изпраща, докато не натиснете „изпрати“ там."
        ),
        "admin.reply_invalid": "Моля, попълнете и темата, и съобщението.",
        "admin.reply_saved": "Отговорът за {name} е запазен.",
        "admin.staff_invalid": (
            "Моля, използвайте валиден имейл и парола с поне 8 знака."
        ),
        "admin.staff_exists": "Вече има акаунт с този имейл.",
        "admin.staff_created": "Създаден е акаунт за {email}.",
        "admin.dog_invalid": (
            "Моля, попълнете името на кучето, възраст в цели години и размер."
        ),
        "admin.photo_invalid": (
            "Моля, изберете снимка във формат JPG, PNG, GIF или WebP."
        ),
        "admin.dog_added": "Добавихте {name} на страницата с кучетата.",
        "admin.dog_saved": "Запазихте данните на {name}.",
        "admin.dog_adopted": "Отбелязахте {name} като осиновено.",
        "admin.dog_available": (
            "Отбелязахте {name} отново като свободно за осиновяване."
        ),
        "admin.reply_suggested_subject": "Относно {dog} - Lend a Paw",
        "admin.reply_suggested_body": (
            "Здравейте, {name},\n\n"
            "Благодарим ви за интереса към осиновяването на {dog}. Ще се радваме "
            "да ви разкажем повече и да уредим среща. Кога би било удобно за "
            "вас?\n\n"
            "С пожелание за успех,\nЕкипът на Lend a Paw"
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
