from flask_template.models import adoption_requests, dogs


def test_get_all_is_empty_at_first(app):
    with app.app_context():
        assert adoption_requests.get_all() == []


def test_create_saves_a_request_for_a_dog(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")
        request_id = adoption_requests.create(
            dog_id, "Test Person", "0000000000", "test@example.com"
        )
        saved = adoption_requests.get_all()[0]
        assert saved["id"] == request_id
        assert saved["dog_id"] == dog_id
        assert saved["name"] == "Test Person"
        assert saved["phone"] == "0000000000"
        assert saved["email"] == "test@example.com"


def test_get_all_returns_requests_newest_first(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")
        adoption_requests.create(dog_id, "First", "1", "first@example.com")
        adoption_requests.create(dog_id, "Second", "2", "second@example.com")
        assert [request["name"] for request in adoption_requests.get_all()] == [
            "Second",
            "First",
        ]
