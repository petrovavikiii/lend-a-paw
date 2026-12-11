"""Sample data, so every page looks real while you build and design it.

Run with `uv run flask --app flask_template seed-db` (after `init-db`).
Add a few rows for every new feature here, using the model functions.
"""

import click
from flask.cli import with_appcontext
from werkzeug.security import generate_password_hash

from .models import adoption_requests, dog_tags, dogs, staff


def add_dog(name, age_years, size, photo, personality, traits):
    """Add one sample dog with its personality types and traits."""
    dog_id = dogs.create(name, age_years, size, photo)
    for value in personality:
        dog_tags.create(dog_id, "personality", value)
    for value in traits:
        dog_tags.create(dog_id, "trait", value)
    return dog_id


def seed():
    """Fill the tables with sample dogs and adoption requests."""
    bruno_id = add_dog(
        "Bruno",
        3,
        "Large",
        "img/dogs/bruno.svg",
        ["Playful", "Gentle"],
        ["Good with children", "Loves long walks"],
    )
    add_dog(
        "Luna",
        2,
        "Medium",
        "img/dogs/luna.svg",
        ["Calm", "Affectionate"],
        ["House-trained", "Good with cats"],
    )
    add_dog(
        "Max",
        5,
        "Large",
        "img/dogs/max.svg",
        ["Calm", "Loyal"],
        ["House-trained", "Quiet"],
    )
    add_dog(
        "Bella",
        1,
        "Small",
        "img/dogs/bella.svg",
        ["Energetic", "Curious"],
        ["Loves toys", "Needs a garden"],
    )
    add_dog(
        "Rocky",
        4,
        "Medium",
        "img/dogs/rocky.svg",
        ["Shy", "Gentle"],
        ["Needs a quiet home", "Good with other dogs"],
    )
    daisy_id = add_dog(
        "Daisy",
        6,
        "Small",
        "img/dogs/daisy.svg",
        ["Affectionate", "Calm"],
        ["House-trained", "Loves cuddles"],
    )

    adoption_requests.create(
        bruno_id, "Sample Person", "0000000000", "sample@example.com"
    )
    adoption_requests.create(
        daisy_id, "Another Sample", "0000000001", "another@example.com"
    )


@click.command("create-owner")
@click.option("--email", prompt="Email")
@click.option(
    "--password",
    prompt="Password",
    hide_input=True,
    confirmation_prompt=True,
)
@with_appcontext
def create_owner_command(email, password):
    """Create the shelter's first staff account (the owner)."""
    email = email.strip().lower()
    if "@" not in email:
        raise click.ClickException("Please give a valid email address.")
    if len(password) < 8:
        raise click.ClickException("The password must be at least 8 characters.")
    if staff.get_by_email(email) is not None:
        raise click.ClickException("An account with that email already exists.")

    staff.create(email, generate_password_hash(password), is_owner=True)
    click.echo(f"Created the owner account for {email}.")


@click.command("seed-db")
@with_appcontext
def seed_db_command():
    """Fill the database with sample data."""
    seed()
    click.echo("Added sample data.")


def init_app(app):
    app.cli.add_command(seed_db_command)
    app.cli.add_command(create_owner_command)
