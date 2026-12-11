from flask_template.models import staff


def test_seed_db_runs(app):
    result = app.test_cli_runner().invoke(args=["seed-db"])
    assert result.exit_code == 0
    assert "Added sample data" in result.output


def test_create_owner_command_creates_an_owner(app):
    result = app.test_cli_runner().invoke(
        args=["create-owner"],
        input="owner@example.com\nsample12345\nsample12345\n",
    )

    assert result.exit_code == 0
    with app.app_context():
        account = staff.get_by_email("owner@example.com")
        assert account["is_owner"] == 1


def test_create_owner_command_refuses_an_existing_email(app):
    with app.app_context():
        staff.create("owner@example.com", "hashed", is_owner=True)

    result = app.test_cli_runner().invoke(
        args=["create-owner"],
        input="owner@example.com\nsample12345\nsample12345\n",
    )

    assert result.exit_code != 0
    assert "already exists" in result.output
