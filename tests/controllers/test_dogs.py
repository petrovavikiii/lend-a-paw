from flask_template.models import dog_tags, dogs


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
