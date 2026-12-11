from flask_template.models import dog_tags, dogs


def test_create_adds_a_tag_to_a_dog(app):
    with app.app_context():
        dog_id = dogs.create("Luna", 2, "Medium")
        dog_tags.create(dog_id, "personality", "Calm")
        assert dog_tags.get_by_dog(dog_id)[0]["value"] == "Calm"


def test_get_all_returns_tags_of_every_dog(app):
    with app.app_context():
        bruno_id = dogs.create("Bruno", 3, "Large")
        luna_id = dogs.create("Luna", 2, "Medium")
        dog_tags.create(bruno_id, "trait", "Playful")
        dog_tags.create(luna_id, "trait", "Calm")
        values = [tag["value"] for tag in dog_tags.get_all()]
        assert values == ["Playful", "Calm"]


def test_get_by_dog_keeps_personality_and_trait_apart(app):
    with app.app_context():
        dog_id = dogs.create("Rocky", 4, "Medium")
        dog_tags.create(dog_id, "personality", "Shy")
        dog_tags.create(dog_id, "trait", "Needs a quiet home")
        tags = {tag["kind"]: tag["value"] for tag in dog_tags.get_by_dog(dog_id)}
        assert tags == {"personality": "Shy", "trait": "Needs a quiet home"}


def test_get_by_dog_returns_nothing_for_an_unknown_dog(app):
    with app.app_context():
        assert dog_tags.get_by_dog(999) == []


def test_get_personality_values_are_unique_and_sorted(app):
    with app.app_context():
        bruno_id = dogs.create("Bruno", 3, "Large")
        luna_id = dogs.create("Luna", 2, "Medium")
        dog_tags.create(bruno_id, "personality", "Playful")
        dog_tags.create(bruno_id, "personality", "Calm")
        dog_tags.create(luna_id, "personality", "Calm")
        dog_tags.create(bruno_id, "trait", "House-trained")
        assert dog_tags.get_personality_values() == ["Calm", "Playful"]


def test_delete_for_dog_removes_only_that_dogs_tags(app):
    with app.app_context():
        bruno_id = dogs.create("Bruno", 3, "Large")
        luna_id = dogs.create("Luna", 2, "Medium")
        dog_tags.create(bruno_id, "personality", "Playful")
        dog_tags.create(luna_id, "personality", "Calm")
        dog_tags.delete_for_dog(bruno_id)
        assert dog_tags.get_by_dog(bruno_id) == []
        assert len(dog_tags.get_by_dog(luna_id)) == 1
