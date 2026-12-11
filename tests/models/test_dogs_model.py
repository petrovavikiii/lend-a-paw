from flask_template.models import dogs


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
