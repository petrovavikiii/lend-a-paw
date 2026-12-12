import io

from werkzeug.security import generate_password_hash

from flask_template.models import adoption_requests, dog_tags, dog_words, dogs, staff


def add_staff(app, email="owner@example.com", password="secret123", is_owner=False):
    with app.app_context():
        return staff.create(email, generate_password_hash(password), is_owner)


def sign_in(client, email="owner@example.com", password="secret123"):
    return client.post(
        "/admin/login",
        data={"email": email, "password": password},
        follow_redirects=True,
    )


def make_dog(app, name="Nala", age=2, size="Small", photo="", available=True, story=""):
    with app.app_context():
        return dogs.create(name, age, size, photo, available, story)


def make_request(app, dog_id, name="Test Person"):
    with app.app_context():
        return adoption_requests.create(dog_id, name, "0000000000", "test@example.com")


def test_login_page_loads(client):
    response = client.get("/admin/login")

    assert response.status_code == 200
    assert b"Staff sign in" in response.data


def test_admin_home_requires_sign_in(client):
    response = client.get("/admin/")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/admin/login")


def test_wrong_password_is_refused(app, client):
    add_staff(app)

    response = sign_in(client, password="wrong-password")

    assert b"do not match a staff account" in response.data


def test_staff_can_sign_in(app, client):
    add_staff(app)

    response = sign_in(client)

    assert response.status_code == 200
    assert b"Shelter admin" in response.data
    assert b"owner@example.com" in response.data
    assert b"Add a dog" in response.data


def test_signing_out_locks_the_admin_area_again(app, client):
    add_staff(app)
    sign_in(client)

    client.post("/admin/logout", follow_redirects=True)
    response = client.get("/admin/")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/admin/login")


def test_owner_can_add_a_staff_account(app, client):
    add_staff(app, is_owner=True)
    sign_in(client)

    response = client.post(
        "/admin/staff",
        data={"email": "colleague@example.com", "password": "another123"},
        follow_redirects=True,
    )

    assert b"Account created for colleague@example.com" in response.data
    with app.app_context():
        assert staff.get_by_email("colleague@example.com") is not None


def test_a_non_owner_cannot_add_staff(app, client):
    add_staff(app, is_owner=False)
    sign_in(client)

    response = client.get("/admin/staff")

    assert response.status_code == 403


def test_adding_staff_with_the_same_email_is_refused(app, client):
    add_staff(app, is_owner=True)
    sign_in(client)

    response = client.post(
        "/admin/staff",
        data={"email": "owner@example.com", "password": "another123"},
        follow_redirects=True,
    )

    assert b"already exists" in response.data
    with app.app_context():
        assert len(staff.get_all()) == 1


def test_adding_staff_with_a_short_password_is_refused(app, client):
    add_staff(app, is_owner=True)
    sign_in(client)

    response = client.post(
        "/admin/staff",
        data={"email": "colleague@example.com", "password": "short"},
        follow_redirects=True,
    )

    assert b"password of at least 8 characters" in response.data
    with app.app_context():
        assert staff.get_by_email("colleague@example.com") is None


def test_adding_a_dog_requires_sign_in(client):
    response = client.get("/admin/dogs/add")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/admin/login")


def test_staff_can_add_a_dog(app, client):
    add_staff(app, is_owner=True)
    sign_in(client)

    response = client.post(
        "/admin/dogs/add",
        data={
            "name": "Nala",
            "age": "2",
            "size": "Small",
            "personality": "Playful, Curious",
            "traits": "Loves cuddles",
            "story": "Nala loves naps in the sun.",
            "photo": (io.BytesIO(b"fake picture"), "nala.png"),
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert b"Nala was added to the dogs page." in response.data
    assert b"Nala" in response.data
    with app.app_context():
        saved = dogs.get_all()[0]
        assert saved["name"] == "Nala"
        assert saved["age_years"] == 2
        assert saved["size"] == "Small"
        assert saved["story"] == "Nala loves naps in the sun."
        assert saved["photo"].startswith("img/uploads/")
        tags = dog_tags.get_by_dog(saved["id"])
        assert [tag["value"] for tag in tags] == [
            "Playful",
            "Curious",
            "Loves cuddles",
        ]


def test_adding_a_dog_without_a_photo_still_works(app, client):
    add_staff(app)
    sign_in(client)

    response = client.post(
        "/admin/dogs/add",
        data={"name": "Nala", "age": "2", "size": "Small"},
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert b"Nala was added to the dogs page." in response.data
    with app.app_context():
        assert dogs.get_all()[0]["photo"] == ""


def test_adding_a_dog_with_a_bad_age_is_refused(app, client):
    add_staff(app)
    sign_in(client)

    response = client.post(
        "/admin/dogs/add",
        data={"name": "Nala", "age": "two", "size": "Small"},
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert b"whole-number age" in response.data
    with app.app_context():
        assert dogs.get_all() == []


def test_adding_a_dog_with_a_bad_photo_type_is_refused(app, client):
    add_staff(app)
    sign_in(client)

    response = client.post(
        "/admin/dogs/add",
        data={
            "name": "Nala",
            "age": "2",
            "size": "Small",
            "photo": (io.BytesIO(b"not a picture"), "nala.txt"),
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    assert b"JPG, PNG, GIF or WebP" in response.data
    with app.app_context():
        assert dogs.get_all() == []


def test_manage_dogs_requires_sign_in(client):
    response = client.get("/admin/dogs")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/admin/login")


def test_staff_see_every_dog_with_actions(app, client):
    add_staff(app)
    make_dog(app)
    sign_in(client)

    response = client.get("/admin/dogs")

    assert response.status_code == 200
    assert b"Nala" in response.data
    assert b"Edit" in response.data
    assert b"Mark as adopted" in response.data


def test_edit_page_comes_prefilled(app, client):
    add_staff(app)
    dog_id = make_dog(app, story="Nala loves naps in the sun.")
    with app.app_context():
        dog_tags.create(dog_id, "personality", "Playful")
        dog_tags.create(dog_id, "trait", "Loves cuddles")
    sign_in(client)

    response = client.get(f"/admin/dogs/{dog_id}/edit")

    assert response.status_code == 200
    assert b'value="Nala"' in response.data
    assert b'value="2"' in response.data
    assert b'value="Playful"' in response.data
    assert b'value="Loves cuddles"' in response.data
    assert b"Nala loves naps in the sun." in response.data


def test_editing_a_dog_saves_the_changes(app, client):
    add_staff(app)
    dog_id = make_dog(app)
    with app.app_context():
        dog_tags.create(dog_id, "personality", "Playful")
    sign_in(client)

    response = client.post(
        f"/admin/dogs/{dog_id}/edit",
        data={
            "name": "Nala II",
            "age": "3",
            "size": "Medium",
            "personality": "Calm, Shy",
            "traits": "Quiet",
            "story": "Nala II is a calm dog now.",
        },
        follow_redirects=True,
    )

    assert b"Nala II" in response.data
    assert b"details were saved." in response.data
    with app.app_context():
        dog = dogs.get_by_id(dog_id)
        assert dog["name"] == "Nala II"
        assert dog["age_years"] == 3
        assert dog["size"] == "Medium"
        assert dog["story"] == "Nala II is a calm dog now."
        tags = dog_tags.get_by_dog(dog_id)
        assert [tag["value"] for tag in tags] == ["Calm", "Shy", "Quiet"]


def test_editing_without_a_new_photo_keeps_the_old_one(app, client):
    add_staff(app)
    dog_id = make_dog(app, photo="img/dogs/bruno.svg")
    sign_in(client)

    client.post(
        f"/admin/dogs/{dog_id}/edit",
        data={"name": "Nala", "age": "2", "size": "Small"},
        follow_redirects=True,
    )

    with app.app_context():
        assert dogs.get_by_id(dog_id)["photo"] == "img/dogs/bruno.svg"


def test_editing_with_a_new_photo_replaces_it(app, client):
    add_staff(app)
    dog_id = make_dog(app, photo="img/dogs/bruno.svg")
    sign_in(client)

    client.post(
        f"/admin/dogs/{dog_id}/edit",
        data={
            "name": "Nala",
            "age": "2",
            "size": "Small",
            "photo": (io.BytesIO(b"fake picture"), "nala.png"),
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )

    with app.app_context():
        assert dogs.get_by_id(dog_id)["photo"].startswith("img/uploads/")


def test_editing_an_unknown_dog_is_not_found(app, client):
    add_staff(app)
    sign_in(client)

    response = client.get("/admin/dogs/999/edit")

    assert response.status_code == 404


def test_marking_a_dog_adopted_changes_its_status(app, client):
    add_staff(app)
    dog_id = make_dog(app)
    sign_in(client)

    response = client.post(f"/admin/dogs/{dog_id}/availability", follow_redirects=True)

    assert b"Nala is now marked as adopted." in response.data
    with app.app_context():
        assert dogs.get_by_id(dog_id)["available"] == 0

    public_page = client.get("/dogs/")
    assert b"Already has a home" in public_page.data


def test_marking_a_dog_available_again_changes_its_status(app, client):
    add_staff(app)
    dog_id = make_dog(app, available=False)
    sign_in(client)

    response = client.post(f"/admin/dogs/{dog_id}/availability", follow_redirects=True)

    assert b"Nala is available for adoption again." in response.data
    with app.app_context():
        assert dogs.get_by_id(dog_id)["available"] == 1


def test_changing_a_missing_dogs_availability_is_not_found(app, client):
    add_staff(app)
    sign_in(client)

    response = client.post("/admin/dogs/999/availability")

    assert response.status_code == 404


def test_adoption_requests_require_sign_in(client):
    response = client.get("/admin/requests")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/admin/login")


def test_staff_see_every_adoption_request(app, client):
    add_staff(app)
    dog_id = make_dog(app, "Nala")
    with app.app_context():
        adoption_requests.create(
            dog_id, "Test Person", "0000000000", "test@example.com"
        )
    sign_in(client)

    response = client.get("/admin/requests")

    assert response.status_code == 200
    assert b"Test Person" in response.data
    assert b"Nala" in response.data
    assert b"0000000000" in response.data
    assert b"test@example.com" in response.data


def test_adoption_requests_page_says_when_there_are_none(app, client):
    add_staff(app)
    sign_in(client)

    response = client.get("/admin/requests")

    assert b"No adoption requests yet." in response.data


def test_request_page_requires_sign_in(client):
    response = client.get("/admin/requests/1")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/admin/login")


def test_request_page_suggests_a_reply(app, client):
    add_staff(app)
    dog_id = make_dog(app, "Nala")
    request_id = make_request(app, dog_id)
    sign_in(client)

    response = client.get(f"/admin/requests/{request_id}")

    assert response.status_code == 200
    assert b"Reply to Test Person" in response.data
    assert b"About Nala - Lend a Paw" in response.data
    assert b"Hello Test Person" in response.data


def test_saving_a_reply_keeps_it_and_marks_the_request(app, client):
    add_staff(app)
    dog_id = make_dog(app, "Nala")
    request_id = make_request(app, dog_id)
    sign_in(client)

    response = client.post(
        f"/admin/requests/{request_id}",
        data={"subject": "About Nala", "body": "We would love to meet you."},
        follow_redirects=True,
    )

    assert b"Reply saved for Test Person." in response.data
    assert b"Replied" in response.data
    with app.app_context():
        saved = adoption_requests.get_by_id(request_id)
        assert saved["reply_subject"] == "About Nala"
        assert saved["reply_body"] == "We would love to meet you."
        assert saved["replied"] == 1


def test_saving_a_reply_with_a_missing_message_is_refused(app, client):
    add_staff(app)
    dog_id = make_dog(app, "Nala")
    request_id = make_request(app, dog_id)
    sign_in(client)

    response = client.post(
        f"/admin/requests/{request_id}",
        data={"subject": "About Nala", "body": ""},
        follow_redirects=True,
    )

    assert b"both the subject and the message" in response.data
    with app.app_context():
        assert adoption_requests.get_by_id(request_id)["replied"] == 0


def test_request_page_returns_404_for_an_unknown_request(app, client):
    add_staff(app)
    sign_in(client)

    assert client.get("/admin/requests/999").status_code == 404


def test_requests_list_shows_replied_and_waiting(app, client):
    add_staff(app)
    dog_id = make_dog(app, "Nala")
    make_request(app, dog_id, "First Person")
    replied_id = make_request(app, dog_id, "Second Person")
    with app.app_context():
        adoption_requests.save_reply(replied_id, "Hello", "A message.")
    sign_in(client)

    response = client.get("/admin/requests")

    assert response.status_code == 200
    assert b"Replied" in response.data
    assert b"Waiting" in response.data


def test_a_request_without_a_reply_has_no_send_button(app, client):
    add_staff(app)
    dog_id = make_dog(app, "Nala")
    request_id = make_request(app, dog_id)
    sign_in(client)

    response = client.get(f"/admin/requests/{request_id}")

    assert b"Send in email app" not in response.data


def test_a_saved_reply_can_be_sent_from_the_email_app(app, client):
    add_staff(app)
    dog_id = make_dog(app, "Nala")
    request_id = make_request(app, dog_id)
    sign_in(client)
    client.post(
        f"/admin/requests/{request_id}",
        data={"subject": "About Nala", "body": "We would love to meet you."},
        follow_redirects=True,
    )

    response = client.get(f"/admin/requests/{request_id}")

    assert b"Send in email app" in response.data
    assert b"mailto:test@example.com" in response.data
    assert b"subject=About%20Nala" in response.data
    assert b"body=We%20would%20love%20to%20meet%20you." in response.data


def test_login_page_is_translated_into_bulgarian(client):
    client.get("/language/bg")
    response = client.get("/admin/login")

    for text in ("Вход за екипа", "Имейл", "Парола", "Влез"):
        assert text.encode() in response.data


def test_a_wrong_password_is_explained_in_bulgarian(app, client):
    add_staff(app)
    client.get("/language/bg")

    response = sign_in(client, password="wrong-password")

    assert "Този имейл и парола не съвпадат".encode() in response.data


def test_admin_home_is_translated_into_bulgarian(app, client):
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.get("/admin/")

    for text in (
        "Админ панел",
        "Служебни акаунти",
        "Управление на кучетата",
        "Добави куче",
        "Заявки за осиновяване",
        "Изход",
    ):
        assert text.encode() in response.data


def test_manage_dogs_is_translated_into_bulgarian(app, client):
    make_dog(app)
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.get("/admin/dogs")

    for text in (
        "Управление на кучетата",
        "Малко",
        "Свободно",
        "Редактирай",
        "Отбележи като осиновено",
        "Добави куче",
    ):
        assert text.encode() in response.data


def test_add_dog_form_is_translated_into_bulgarian(app, client):
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.get("/admin/dogs/add")

    for text in (
        "Добави куче",
        "Име",
        "Възраст в години",
        "Размер",
        "Снимка",
        "Типове характер",
        "Особености",
        "История",
        "Добави кучето",
    ):
        assert text.encode() in response.data


def test_edit_dog_form_is_translated_into_bulgarian(app, client):
    dog_id = make_dog(app)
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.get(f"/admin/dogs/{dog_id}/edit")

    for text in (
        "Редактирай Nala",
        "Нова снимка",
        "Запази промените",
        "Малко",
    ):
        assert text.encode() in response.data


def test_add_staff_form_is_translated_into_bulgarian(app, client):
    add_staff(app, is_owner=True)
    sign_in(client)
    client.get("/language/bg")

    response = client.get("/admin/staff")

    for text in ("Добави служебен акаунт", "Имейл", "Парола", "Създай акаунт"):
        assert text.encode() in response.data


def test_requests_list_is_translated_into_bulgarian(app, client):
    dog_id = make_dog(app)
    make_request(app, dog_id)
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.get("/admin/requests")

    for text in (
        "Заявки за осиновяване",
        "иска да осинови",
        "Чака",
        "Напиши отговор",
    ):
        assert text.encode() in response.data


def test_an_empty_requests_list_is_translated_into_bulgarian(app, client):
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.get("/admin/requests")

    assert "Още няма заявки за осиновяване.".encode() in response.data


def test_the_reply_page_is_translated_into_bulgarian(app, client):
    dog_id = make_dog(app)
    request_id = make_request(app, dog_id)
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.get(f"/admin/requests/{request_id}")

    for text in (
        "Отговор до Test Person",
        "Относно Nala - Lend a Paw",
        "Здравейте, Test Person",
        "Питаха за",
        "Тема",
        "Съобщение",
        "Запази отговора",
    ):
        assert text.encode() in response.data


def test_saving_a_reply_in_bulgarian_explains_in_bulgarian(app, client):
    dog_id = make_dog(app)
    request_id = make_request(app, dog_id)
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.post(
        f"/admin/requests/{request_id}",
        data={"subject": "Здравей", "body": "Ще се свържем с вас."},
        follow_redirects=True,
    )

    assert "Отговорът за Test Person е запазен.".encode() in response.data
    assert "Отговорено".encode() in response.data


def test_marking_a_dog_adopted_in_bulgarian_explains_in_bulgarian(app, client):
    dog_id = make_dog(app)
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.post(f"/admin/dogs/{dog_id}/availability", follow_redirects=True)

    assert "Отбелязахте Nala като осиновено.".encode() in response.data


def test_adding_a_dog_in_bulgarian_thanks_in_bulgarian(app, client):
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.post(
        "/admin/dogs/add",
        data={"name": "Nala", "age": "2", "size": "Small"},
        follow_redirects=True,
    )

    assert "Добавихте Nala на страницата с кучетата.".encode() in response.data


def test_the_language_choice_survives_sign_in(app, client):
    add_staff(app)
    client.get("/language/bg")

    response = sign_in(client)

    assert "Админ панел".encode() in response.data


def test_the_language_choice_survives_sign_out(app, client):
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.post("/admin/logout", follow_redirects=True)

    assert "Вход за екипа".encode() in response.data


def test_the_words_page_lists_the_saved_words(app, client):
    with app.app_context():
        dog_words.upsert("Playful", "Игриво")
    add_staff(app)
    sign_in(client)

    response = client.get("/admin/words")

    assert b"Bulgarian words" in response.data
    assert b"Playful" in response.data
    assert "Игриво".encode() in response.data


def test_staff_can_add_a_word(app, client):
    add_staff(app)
    sign_in(client)

    response = client.post(
        "/admin/words",
        data={"english": "Cuddly", "bulgarian": "Гушкаво"},
        follow_redirects=True,
    )

    assert b"Saved Cuddly" in response.data
    with app.app_context():
        assert dog_words.get_map() == {"cuddly": "Гушкаво"}


def test_staff_can_correct_a_word(app, client):
    with app.app_context():
        dog_words.upsert("Playful", "Игриво")
    add_staff(app)
    sign_in(client)

    response = client.post(
        "/admin/words",
        data={"english": "Playful", "bulgarian": "Весело"},
        follow_redirects=True,
    )

    assert b"Saved Playful" in response.data
    with app.app_context():
        assert dog_words.get_map() == {"playful": "Весело"}
        assert len(dog_words.get_all()) == 1


def test_a_word_needs_both_languages(app, client):
    add_staff(app)
    sign_in(client)

    response = client.post(
        "/admin/words",
        data={"english": "Cuddly", "bulgarian": "  "},
        follow_redirects=True,
    )

    assert b"fill in both the English word" in response.data
    with app.app_context():
        assert dog_words.get_all() == []


def test_the_words_page_is_translated_into_bulgarian(app, client):
    with app.app_context():
        dog_words.upsert("Playful", "Игриво")
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.get("/admin/words")

    for text in (
        "Български думи",
        "Дума на английски",
        "Дума на български",
        "Добави дума",
    ):
        assert text.encode() in response.data


def test_the_admin_dog_list_shows_bulgarian_words(app, client):
    dog_id = make_dog(app)
    with app.app_context():
        dog_tags.create(dog_id, "personality", "Playful")
        dog_tags.create(dog_id, "trait", "Good with children")
        dog_words.upsert("Playful", "Игриво")
        dog_words.upsert("Good with children", "Добро с деца")
    add_staff(app)
    sign_in(client)
    client.get("/language/bg")

    response = client.get("/admin/dogs")

    assert "Игриво".encode() in response.data
    assert "Добро с деца".encode() in response.data
