from werkzeug.security import generate_password_hash

from flask_template.models import staff


def add_staff(app, email="owner@example.com", password="secret123", is_owner=False):
    with app.app_context():
        return staff.create(email, generate_password_hash(password), is_owner)


def sign_in(client, email="owner@example.com", password="secret123"):
    return client.post(
        "/admin/login",
        data={"email": email, "password": password},
        follow_redirects=True,
    )


def test_login_page_loads(client):
    response = client.get("/admin/login")

    assert response.status_code == 200
    assert b"Staff sign in" in response.data


def test_admin_home_requires_sign_in(client):
    response = client.get("/admin/")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/admin/login")


def test_wrong_password_is_refused(app, client):
    add_staff(app)

    response = sign_in(client, password="wrong-password")

    assert b"do not match a staff account" in response.data


def test_staff_can_sign_in(app, client):
    add_staff(app)

    response = sign_in(client)

    assert response.status_code == 200
    assert b"Shelter admin" in response.data
    assert b"owner@example.com" in response.data


def test_signing_out_locks_the_admin_area_again(app, client):
    add_staff(app)
    sign_in(client)

    client.post("/admin/logout", follow_redirects=True)
    response = client.get("/admin/")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/admin/login")


def test_owner_can_add_a_staff_account(app, client):
    add_staff(app, is_owner=True)
    sign_in(client)

    response = client.post(
        "/admin/staff",
        data={"email": "colleague@example.com", "password": "another123"},
        follow_redirects=True,
    )

    assert b"Account created for colleague@example.com" in response.data
    with app.app_context():
        assert staff.get_by_email("colleague@example.com") is not None


def test_a_non_owner_cannot_add_staff(app, client):
    add_staff(app, is_owner=False)
    sign_in(client)

    response = client.get("/admin/staff")

    assert response.status_code == 403


def test_adding_staff_with_the_same_email_is_refused(app, client):
    add_staff(app, is_owner=True)
    sign_in(client)

    response = client.post(
        "/admin/staff",
        data={"email": "owner@example.com", "password": "another123"},
        follow_redirects=True,
    )

    assert b"already exists" in response.data
    with app.app_context():
        assert len(staff.get_all()) == 1


def test_adding_staff_with_a_short_password_is_refused(app, client):
    add_staff(app, is_owner=True)
    sign_in(client)

    response = client.post(
        "/admin/staff",
        data={"email": "colleague@example.com", "password": "short"},
        follow_redirects=True,
    )

    assert b"password of at least 8 characters" in response.data
    with app.app_context():
        assert staff.get_by_email("colleague@example.com") is None
