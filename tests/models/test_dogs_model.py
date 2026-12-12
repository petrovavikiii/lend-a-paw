from flask_template.models import dog_tags, dogs


def test_get_all_is_empty_at_first(app):
    with app.app_context():
        assert dogs.get_all() == []


def test_create_adds_a_dog_and_returns_its_id(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large", "img/dogs/bruno.svg")
        dog = dogs.get_by_id(dog_id)
        assert dog["name"] == "Bruno"
        assert dog["age_years"] == 3
        assert dog["size"] == "Large"
        assert dog["photo"] == "img/dogs/bruno.svg"


def test_create_marks_a_dog_available_by_default(app):
    with app.app_context():
        dog_id = dogs.create("Max", 5, "Large")
        assert dogs.get_by_id(dog_id)["available"] == 1


def test_create_can_add_a_dog_that_already_has_a_home(app):
    with app.app_context():
        dog_id = dogs.create("Max", 5, "Large", available=False)
        assert dogs.get_by_id(dog_id)["available"] == 0


def test_get_all_is_sorted_by_name(app):
    with app.app_context():
        dogs.create("Luna", 2, "Medium")
        dogs.create("Bruno", 3, "Large")
        assert [dog["name"] for dog in dogs.get_all()] == ["Bruno", "Luna"]


def test_get_by_id_returns_none_for_an_unknown_dog(app):
    with app.app_context():
        assert dogs.get_by_id(999) is None


def test_get_all_filters_by_personality(app):
    with app.app_context():
        bruno_id = dogs.create("Bruno", 3, "Large")
        luna_id = dogs.create("Luna", 2, "Medium")
        dog_tags.create(bruno_id, "personality", "Playful")
        dog_tags.create(luna_id, "personality", "Calm")
        assert [dog["name"] for dog in dogs.get_all(personality="Playful")] == ["Bruno"]


def test_get_all_filters_by_size(app):
    with app.app_context():
        dogs.create("Bruno", 3, "Large")
        dogs.create("Bella", 1, "Small")
        assert [dog["name"] for dog in dogs.get_all(size="Small")] == ["Bella"]


def test_get_all_filters_by_age_range(app):
    with app.app_context():
        dogs.create("Bella", 1, "Small")
        dogs.create("Bruno", 3, "Large")
        dogs.create("Daisy", 8, "Small")
        assert [dog["name"] for dog in dogs.get_all(min_age=3, max_age=5)] == ["Bruno"]


def test_get_all_combines_filters(app):
    with app.app_context():
        bruno_id = dogs.create("Bruno", 3, "Large")
        bella_id = dogs.create("Bella", 1, "Small")
        dog_tags.create(bruno_id, "personality", "Playful")
        dog_tags.create(bella_id, "personality", "Playful")
        names = [
            dog["name"] for dog in dogs.get_all(personality="Playful", size="Small")
        ]
        assert names == ["Bella"]


def test_get_all_returns_nothing_when_nothing_matches(app):
    with app.app_context():
        dogs.create("Bruno", 3, "Large")
        assert dogs.get_all(personality="Shy") == []


def test_create_saves_a_story(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large", story="He loves long walks.")
        assert dogs.get_by_id(dog_id)["story"] == "He loves long walks."


def test_update_changes_the_story(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large", story="An old story.")
        dogs.update(dog_id, "Bruno", 3, "Large", "", "A new story.")
        assert dogs.get_by_id(dog_id)["story"] == "A new story."


def test_update_changes_a_dogs_details(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large", "img/dogs/bruno.svg")
        dogs.update(dog_id, "Bruno Jr", 4, "Medium", "img/dogs/max.svg")
        dog = dogs.get_by_id(dog_id)
        assert dog["name"] == "Bruno Jr"
        assert dog["age_years"] == 4
        assert dog["size"] == "Medium"
        assert dog["photo"] == "img/dogs/max.svg"


def test_set_available_marks_a_dog_adopted(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")
        dogs.set_available(dog_id, False)
        assert dogs.get_by_id(dog_id)["available"] == 0


def test_set_available_brings_a_dog_back(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large", available=False)
        dogs.set_available(dog_id, True)
        assert dogs.get_by_id(dog_id)["available"] == 1
