def test_the_header_is_on_every_page(client):
    for path in ("/", "/dogs/", "/admin/login"):
        data = client.get(path).data
        assert b'class="site-brand"' in data
        assert b'class="site-links"' in data
        assert b'class="language-switch"' in data


def test_the_header_has_home_dogs_and_both_languages(client):
    data = client.get("/").data

    for text in (b">Home<", b">Dogs<", b"English", "Български".encode()):
        assert text in data


def test_the_header_marks_the_current_page(client):
    assert b'aria-current="page"' in client.get("/").data
    assert b'aria-current="page"' in client.get("/dogs/").data


def test_the_header_is_translated_into_bulgarian(client):
    client.get("/language/bg")

    data = client.get("/dogs/").data
    assert "Начало".encode() in data
    assert "Кучета".encode() in data
