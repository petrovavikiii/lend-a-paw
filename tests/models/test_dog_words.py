from flask_template.models import dog_words


def test_upsert_adds_a_new_word(app):
    with app.app_context():
        dog_words.upsert("Playful", "Игриво")

        words = dog_words.get_all()
        assert len(words) == 1
        assert words[0]["english"] == "Playful"
        assert words[0]["bulgarian"] == "Игриво"


def test_upsert_changes_the_bulgarian_of_an_existing_word(app):
    with app.app_context():
        dog_words.upsert("Playful", "Игриво")
        dog_words.upsert("Playful", "Весело")

        words = dog_words.get_all()
        assert len(words) == 1
        assert words[0]["bulgarian"] == "Весело"


def test_upsert_matches_english_regardless_of_case(app):
    with app.app_context():
        dog_words.upsert("Playful", "Игриво")
        dog_words.upsert("playful", "Весело")

        words = dog_words.get_all()
        assert len(words) == 1
        assert words[0]["bulgarian"] == "Весело"


def test_get_map_uses_lowercase_english_keys(app):
    with app.app_context():
        dog_words.upsert("Good with children", "Добро с деца")

        assert dog_words.get_map() == {"good with children": "Добро с деца"}


def test_get_all_is_sorted_by_the_english_word(app):
    with app.app_context():
        dog_words.upsert("Playful", "Игриво")
        dog_words.upsert("Calm", "Спокойно")

        assert [word["english"] for word in dog_words.get_all()] == ["Calm", "Playful"]


def test_get_all_is_empty_at_first(app):
    with app.app_context():
        assert dog_words.get_all() == []
