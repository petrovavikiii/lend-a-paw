from flask_template.models import staff


def test_get_all_is_empty_at_first(app):
    with app.app_context():
        assert staff.get_all() == []


def test_create_saves_an_account(app):
    with app.app_context():
        staff.create("owner@example.com", "hashed", is_owner=True)
        account = staff.get_by_email("owner@example.com")
        assert account["email"] == "owner@example.com"
        assert account["password_hash"] == "hashed"
        assert account["is_owner"] == 1


def test_get_by_email_returns_none_for_an_unknown_email(app):
    with app.app_context():
        assert staff.get_by_email("nobody@example.com") is None


def test_get_by_id_returns_none_for_an_unknown_id(app):
    with app.app_context():
        assert staff.get_by_id(999) is None


def test_get_all_lists_every_account_without_passwords(app):
    with app.app_context():
        staff.create("owner@example.com", "hashed")
        accounts = staff.get_all()
        assert [account["email"] for account in accounts] == ["owner@example.com"]
        assert "password_hash" not in accounts[0].keys()
