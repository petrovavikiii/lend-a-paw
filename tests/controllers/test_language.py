def test_switching_to_bulgarian_translates_the_home_page(client):
    response = client.get("/language/bg", follow_redirects=True)

    assert response.status_code == 200
    assert "Кои сме ние".encode() in response.data


def test_the_choice_is_remembered_for_the_next_page(client):
    client.get("/language/bg")

    response = client.get("/")

    assert "Кои сме ние".encode() in response.data


def test_switching_back_to_english_works(client):
    client.get("/language/bg")

    response = client.get("/language/en", follow_redirects=True)

    assert b"Who we are" in response.data


def test_the_first_visit_uses_the_browser_language(client):
    response = client.get("/", headers={"Accept-Language": "bg"})

    assert "Кои сме ние".encode() in response.data


def test_an_unknown_language_is_ignored(client):
    response = client.get("/language/fr", follow_redirects=True)

    assert b"Who we are" in response.data


def test_switching_returns_to_the_page_the_visitor_was_on(client):
    response = client.get("/language/bg", headers={"Referer": "http://localhost/dogs/"})

    assert response.headers["Location"].endswith("/dogs/")


def test_an_off_site_return_address_is_not_used(client):
    response = client.get("/language/bg", headers={"Referer": "https://evil.example/"})

    assert "evil.example" not in response.headers["Location"]
