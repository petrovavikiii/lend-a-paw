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


def test_get_all_with_dogs_includes_the_dog_name(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")
        adoption_requests.create(
            dog_id, "Test Person", "0000000000", "test@example.com"
        )
        request = adoption_requests.get_all_with_dogs()[0]
        assert request["dog_name"] == "Bruno"
        assert request["name"] == "Test Person"


def test_get_all_with_dogs_is_newest_first(app):
    with app.app_context():
        bruno_id = dogs.create("Bruno", 3, "Large")
        luna_id = dogs.create("Luna", 2, "Medium")
        adoption_requests.create(bruno_id, "First", "1", "first@example.com")
        adoption_requests.create(luna_id, "Second", "2", "second@example.com")
        names = [request["name"] for request in adoption_requests.get_all_with_dogs()]
        assert names == ["Second", "First"]


def test_get_by_id_includes_the_dog_name(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")
        request_id = adoption_requests.create(
            dog_id, "Test Person", "0000000000", "test@example.com"
        )
        request = adoption_requests.get_by_id(request_id)
        assert request["dog_name"] == "Bruno"
        assert request["replied"] == 0


def test_get_by_id_returns_none_for_an_unknown_request(app):
    with app.app_context():
        assert adoption_requests.get_by_id(999) is None


def test_save_reply_keeps_a_copy_and_marks_replied(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")
        request_id = adoption_requests.create(
            dog_id, "Test Person", "0000000000", "test@example.com"
        )
        adoption_requests.save_reply(request_id, "Hello", "A friendly message.")
        request = adoption_requests.get_by_id(request_id)
        assert request["reply_subject"] == "Hello"
        assert request["reply_body"] == "A friendly message."
        assert request["replied"] == 1


def test_save_reply_can_update_an_existing_reply(app):
    with app.app_context():
        dog_id = dogs.create("Bruno", 3, "Large")
        request_id = adoption_requests.create(
            dog_id, "Test Person", "0000000000", "test@example.com"
        )
        adoption_requests.save_reply(request_id, "First", "First message.")
        adoption_requests.save_reply(request_id, "Second", "Second message.")
        request = adoption_requests.get_by_id(request_id)
        assert request["reply_subject"] == "Second"
        assert request["reply_body"] == "Second message."
        assert request["replied"] == 1
