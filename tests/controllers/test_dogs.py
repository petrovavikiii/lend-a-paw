from flask_template.models import adoption_requests, dog_tags, dog_words, dogs


def test_dogs_page_shows_a_dog_with_its_details(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large", "img/dogs/bruno.svg")
        dog_tags.create(dog_id, "personality", "Playful")
        dog_tags.create(dog_id, "trait", "Good with children")

    response = client.get("/dogs/")

    assert response.status_code == 200
    for text in (
        b"Bruno",
        b"3 years old",
        b"Large",
        b"Playful",
        b"Good with children",
        b"Available for adoption",
        b"Ask to adopt",
    ):
        assert text in response.data


def test_dogs_page_uses_the_singular_for_a_one_year_old_dog(app, client):
    with app.app_context():
        dogs.create("Bella", 1, "Small")

    response = client.get("/dogs/")

    assert b"1 year old" in response.data


def test_dogs_page_marks_a_dog_that_already_has_a_home(app, client):
    with app.app_context():
        dogs.create("Max", 5, "Large", available=False)

    response = client.get("/dogs/")

    assert b"Already has a home" in response.data
    assert b"Ask to adopt" not in response.data


def test_dogs_page_says_when_no_dogs_are_waiting(client):
    response = client.get("/dogs/")

    assert response.status_code == 200
    assert b"No dogs are looking for a home" in response.data


def test_dogs_page_filters_by_personality(app, client):
    with app.app_context():
        bruno_id = dogs.create("Bruno", 3, "Large")
        luna_id = dogs.create("Luna", 2, "Medium")
        dog_tags.create(bruno_id, "personality", "Playful")
        dog_tags.create(luna_id, "personality", "Calm")

    response = client.get("/dogs/?personality=Playful")

    assert b"Bruno" in response.data
    assert b"Luna" not in response.data


def test_dogs_page_filters_by_size(app, client):
    with app.app_context():
        dogs.create("Bruno", 3, "Large")
        dogs.create("Bella", 1, "Small")

    response = client.get("/dogs/?size=Small")

    assert b"Bella" in response.data
    assert b"Bruno" not in response.data


def test_dogs_page_filters_by_age_group(app, client):
    with app.app_context():
        dogs.create("Bella", 1, "Small")
        dogs.create("Bruno", 4, "Large")

    response = client.get("/dogs/?age=3-to-5")

    assert b"Bruno" in response.data
    assert b"Bella" not in response.data


def test_dogs_page_ignores_unknown_filters(app, client):
    with app.app_context():
        dogs.create("Bruno", 3, "Large")

    response = client.get("/dogs/?size=Huge&age=forever&personality=Unknown")

    assert response.status_code == 200
    assert b"Bruno" in response.data


def test_dogs_page_says_when_no_dogs_match_the_filters(app, client):
    with app.app_context():
        bruno_id = dogs.create("Bruno", 3, "Large")
        dog_tags.create(bruno_id, "personality", "Playful")

    response = client.get("/dogs/?personality=Playful&size=Small")

    assert b"No dogs match those choices" in response.data


def test_adopt_page_shows_a_form_for_the_dog(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")

    response = client.get(f"/dogs/{dog_id}/adopt")

    assert response.status_code == 200
    assert b"Ask to adopt Bruno" in response.data
    assert b'name="name"' in response.data
    assert b'name="phone"' in response.data
    assert b'name="email"' in response.data


def test_adopt_page_returns_404_for_an_unknown_dog(client):
    assert client.get("/dogs/999/adopt").status_code == 404


def test_adopting_saves_the_request_and_thanks_the_visitor(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")

    response = client.post(
        f"/dogs/{dog_id}/adopt",
        data={
            "name": "Test Person",
            "phone": "0000000000",
            "email": "test@example.com",
        },
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert b"Thank you! Your request to adopt Bruno has been sent." in response.data
    with app.app_context():
        saved = adoption_requests.get_all()
        assert len(saved) == 1
        assert saved[0]["dog_id"] == dog_id
        assert saved[0]["name"] == "Test Person"


def test_adopting_with_a_missing_field_saves_nothing(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")

    response = client.post(
        f"/dogs/{dog_id}/adopt",
        data={"name": "Test Person", "phone": "", "email": "test@example.com"},
        follow_redirects=True,
    )

    assert b"Please fill in your name" in response.data
    with app.app_context():
        assert adoption_requests.get_all() == []


def test_adopting_with_a_bad_email_saves_nothing(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")

    response = client.post(
        f"/dogs/{dog_id}/adopt",
        data={"name": "Test Person", "phone": "0000000000", "email": "test"},
        follow_redirects=True,
    )

    assert b"Please fill in your name" in response.data
    with app.app_context():
        assert adoption_requests.get_all() == []


def test_dog_page_shows_everything_about_a_dog(app, client):
    with app.app_context():
        dog_id = dogs.create(
            "Bruno", 3, "Large", "img/dogs/bruno.svg", story="He loves long walks."
        )
        dog_tags.create(dog_id, "personality", "Playful")
        dog_tags.create(dog_id, "trait", "Good with children")

    response = client.get(f"/dogs/{dog_id}")

    assert response.status_code == 200
    assert b"Bruno" in response.data
    assert b"3 years old" in response.data
    assert b"Large" in response.data
    assert b"Playful" in response.data
    assert b"Good with children" in response.data
    assert b"He loves long walks." in response.data
    assert b"Available for adoption" in response.data
    assert b"Ask to adopt" in response.data


def test_dog_page_marks_a_dog_that_already_has_a_home(app, client):
    with app.app_context():
        dog_id = dogs.create("Max", 5, "Large", available=False)

    response = client.get(f"/dogs/{dog_id}")

    assert b"Already has a home" in response.data
    assert b"Ask to adopt" not in response.data


def test_dog_page_returns_404_for_an_unknown_dog(client):
    assert client.get("/dogs/999").status_code == 404


def test_dogs_page_links_to_each_dog_page(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")

    response = client.get("/dogs/")

    assert f'href="/dogs/{dog_id}"'.encode() in response.data


def test_dog_page_makes_the_photo_open_full_screen(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large", "img/dogs/bruno.svg")

    response = client.get(f"/dogs/{dog_id}")

    assert b'class="glightbox dog-profile-photo-link"' in response.data
    assert b"glightbox@3.3.1/dist/js/glightbox.min.js" in response.data
    assert b"/static/js/dog-photo.js" in response.data


def test_dogs_page_is_translated_into_bulgarian(app, client):
    with app.app_context():
        bruno_id = dogs.create("Bruno", 3, "Large")
        dogs.create("Bella", 1, "Small")
        dog_tags.create(bruno_id, "personality", "Playful")

    client.get("/language/bg")
    response = client.get("/dogs/")

    for text in (
        "Нашите кучета",
        "Характер",
        "Всеки размер",
        "Всяка възраст",
        "До 2 години",
        "Покажи кучетата",
        "3 години",
        "Голямо",
        "Свободно за осиновяване",
        "Заяви осиновяване",
        "2 кучета",
    ):
        assert text.encode() in response.data


def test_dogs_page_uses_the_singular_for_one_dog_in_bulgarian(app, client):
    with app.app_context():
        dogs.create("Bella", 1, "Small")

    client.get("/language/bg")
    response = client.get("/dogs/")

    assert "В грижите ни е 1 куче.".encode() in response.data


def test_filtered_dogs_page_is_translated_into_bulgarian(app, client):
    with app.app_context():
        dogs.create("Bella", 1, "Small")

    client.get("/language/bg")
    response = client.get("/dogs/?size=Small")

    assert "1 куче отговаря на избора ви.".encode() in response.data
    assert "Изчисти".encode() in response.data


def test_dog_page_is_translated_into_bulgarian(app, client):
    with app.app_context():
        dog_id = dogs.create(
            "Bruno", 3, "Large", "img/dogs/bruno.svg", story="He loves long walks."
        )
        dog_tags.create(dog_id, "personality", "Playful")
        dog_tags.create(dog_id, "trait", "Good with children")

    client.get("/language/bg")
    response = client.get(f"/dogs/{dog_id}")

    for text in (
        "Всички кучета",
        "За Бруно",
        "3 години",
        "Голямо",
        "Свободно за осиновяване",
        "Характер",
        "Особености",
        "Заяви осиновяване на Бруно",
    ):
        assert text.encode() in response.data


def test_adoption_form_is_translated_into_bulgarian(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")

    client.get("/language/bg")
    response = client.get(f"/dogs/{dog_id}/adopt")

    for text in (
        "Заяви осиновяване на Бруно",
        "Обратно към всички кучета",
        "Бруно е на 3 години и е голямо по размер.",
        "Вашето име",
        "Телефон",
        "Имейл",
        "Изпрати заявка",
    ):
        assert text.encode() in response.data


def test_adopting_in_bulgarian_thanks_the_visitor_in_bulgarian(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")

    client.get("/language/bg")
    response = client.post(
        f"/dogs/{dog_id}/adopt",
        data={
            "name": "Test Person",
            "phone": "0000000000",
            "email": "test@example.com",
        },
        follow_redirects=True,
    )

    assert (
        "Благодарим ви! Заявката ви за осиновяване на Бруно е изпратена.".encode()
        in response.data
    )


def test_adopting_in_bulgarian_with_a_missing_field_explains_in_bulgarian(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")

    client.get("/language/bg")
    response = client.post(
        f"/dogs/{dog_id}/adopt",
        data={"name": "Test Person", "phone": "", "email": "test@example.com"},
        follow_redirects=True,
    )

    assert "Моля, попълнете името си".encode() in response.data
    with app.app_context():
        assert adoption_requests.get_all() == []


def test_dogs_page_uses_the_browser_language(app, client):
    with app.app_context():
        dogs.create("Bruno", 3, "Large")

    response = client.get("/dogs/", headers={"Accept-Language": "bg"})

    assert "Нашите кучета".encode() in response.data


def test_dogs_page_shows_bulgarian_words_when_they_exist(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")
        dog_tags.create(dog_id, "personality", "Playful")
        dog_tags.create(dog_id, "trait", "Good with children")
        dog_words.upsert("Playful", "Игриво")
        dog_words.upsert("Good with children", "Добро с деца")

    client.get("/language/bg")
    response = client.get("/dogs/")

    assert "Игриво".encode() in response.data
    assert "Добро с деца".encode() in response.data
    assert b">Playful<" not in response.data


def test_dogs_page_keeps_a_word_in_english_when_it_has_no_translation(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")
        dog_tags.create(dog_id, "personality", "Playful")

    client.get("/language/bg")
    response = client.get("/dogs/")

    assert b"Playful" in response.data


def test_the_personality_filter_shows_bulgarian_but_still_filters(app, client):
    with app.app_context():
        bruno_id = dogs.create("Bruno", 3, "Large")
        dogs.create("Luna", 2, "Medium")
        dog_tags.create(bruno_id, "personality", "Playful")
        dog_words.upsert("Playful", "Игриво")

    client.get("/language/bg")
    response = client.get("/dogs/?personality=Playful")

    assert b'value="Playful"' in response.data
    assert "Игриво".encode() in response.data
    assert "Бруно".encode() in response.data
    assert "Луна".encode() not in response.data


def test_a_dogs_page_shows_bulgarian_words(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")
        dog_tags.create(dog_id, "personality", "Playful")
        dog_tags.create(dog_id, "trait", "Good with children")
        dog_words.upsert("Playful", "Игриво")
        dog_words.upsert("Good with children", "Добро с деца")

    client.get("/language/bg")
    response = client.get(f"/dogs/{dog_id}")

    assert "Игриво".encode() in response.data
    assert "Добро с деца".encode() in response.data


def test_english_dogs_page_still_shows_english_words(app, client):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")
        dog_tags.create(dog_id, "personality", "Playful")
        dog_words.upsert("Playful", "Игриво")

    response = client.get("/dogs/")

    assert b"Playful" in response.data
    assert "Игриво".encode() not in response.data


def test_dogs_page_shows_bulgarian_dog_names(app, client):
    with app.app_context():
        dogs.create("Daisy", 1, "Small")

    client.get("/language/bg")
    response = client.get("/dogs/")

    assert "Дейзи".encode() in response.data
    assert b">Daisy<" not in response.data


def test_a_new_name_is_spelled_automatically(app, client):
    with app.app_context():
        dogs.create("Molly", 2, "Medium")

    client.get("/language/bg")
    response = client.get("/dogs/")

    assert "Моли".encode() in response.data


def test_a_dogs_page_uses_the_bulgarian_name_everywhere(app, client):
    with app.app_context():
        dog_id = dogs.create("Daisy", 1, "Small", story="She loves the sofa.")

    client.get("/language/bg")
    response = client.get(f"/dogs/{dog_id}")

    for text in (
        "Дейзи",
        "За Дейзи",
        "Заяви осиновяване на Дейзи",
    ):
        assert text.encode() in response.data
    assert b"About Daisy" not in response.data


def test_the_adoption_form_uses_the_bulgarian_name(app, client):
    with app.app_context():
        dog_id = dogs.create("Daisy", 1, "Small")

    client.get("/language/bg")
    response = client.get(f"/dogs/{dog_id}/adopt")

    assert "Заяви осиновяване на Дейзи".encode() in response.data
    assert "Дейзи е на 1 година".encode() in response.data


def test_the_thank_you_message_uses_the_bulgarian_name(app, client):
    with app.app_context():
        dog_id = dogs.create("Daisy", 1, "Small")

    client.get("/language/bg")
    response = client.post(
        f"/dogs/{dog_id}/adopt",
        data={"name": "Test", "phone": "000", "email": "test@example.com"},
        follow_redirects=True,
    )

    assert "Заявката ви за осиновяване на Дейзи е изпратена.".encode() in response.data


def test_the_english_page_keeps_the_stored_name(app, client):
    with app.app_context():
        dogs.create("Daisy", 1, "Small")

    response = client.get("/dogs/")

    assert b"Daisy" in response.data
    assert "Дейзи".encode() not in response.data
