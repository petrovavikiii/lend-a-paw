from flask_template.translit import to_cyrillic


def test_common_names_keep_their_usual_bulgarian_spelling():
    names = {
        "Bella": "Бела",
        "Bruno": "Бруно",
        "Daisy": "Дейзи",
        "Dobby": "Доби",
        "Luna": "Луна",
        "Maddie": "Мади",
        "Max": "Макс",
        "Rocky": "Роки",
    }

    for latin, cyrillic in names.items():
        assert to_cyrillic(latin) == cyrillic


def test_new_names_are_spelled_by_sound():
    assert to_cyrillic("Molly") == "Моли"
    assert to_cyrillic("Charlie") == "Чарли"
    assert to_cyrillic("Lucy") == "Луси"
    assert to_cyrillic("Bailey") == "Бейли"
    assert to_cyrillic("Oscar") == "Оскар"


def test_two_of_the_same_consonant_make_one_sound():
    assert to_cyrillic("Molly") == "Моли"
    assert to_cyrillic("Nelly") == "Нели"


def test_spaces_and_hyphens_stay_between_the_words():
    assert to_cyrillic("Max-Lee") == "Макс-Ли"
    assert to_cyrillic("Max Junior") == "Макс Джуниор"


def test_a_name_already_in_cyrillic_is_not_changed():
    assert to_cyrillic("Макс 2") == "Макс 2"


def test_an_empty_name_stays_empty():
    assert to_cyrillic("") == ""
