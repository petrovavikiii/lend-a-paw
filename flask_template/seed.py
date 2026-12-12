"""Sample data, so every page looks real while you build and design it.

Run with `uv run flask --app flask_template seed-db` (after `init-db`).
Add a few rows for every new feature here, using the model functions.
"""

import click
from flask.cli import with_appcontext
from werkzeug.security import generate_password_hash

from .models import adoption_requests, dog_tags, dog_words, dogs, staff

# The common personality types and traits, and how they read in Bulgarian.
SAMPLE_WORDS = {
    "Playful": "Игриво",
    "Gentle": "Нежно",
    "Calm": "Спокойно",
    "Affectionate": "Привързано",
    "Loyal": "Лоялно",
    "Energetic": "Енергично",
    "Curious": "Любопитно",
    "Shy": "Срамежливо",
    "Cuddly": "Гушкаво",
    "Good with children": "Добро с деца",
    "Good with cats": "Добро с котки",
    "Good with other dogs": "Добро с други кучета",
    "Loves long walks": "Обича дълги разходки",
    "House-trained": "Обучено на тоалет",
    "Quiet": "Тихо",
    "Loves toys": "Обича играчки",
    "Loves cuddles": "Обича гушкане",
    "Loves socks": "Обича чорапи",
    "Needs a garden": "Нуждае се от градина",
    "Needs a quiet home": "Нуждае се от спокоен дом",
    "Needs a backyard": "Нуждае се от двор",
    "Tends to pull shoes": "Дърпа обувки",
}


def add_dog(name, age_years, size, photo, personality, traits, story=""):
    """Add one sample dog with its personality types, traits and story."""
    dog_id = dogs.create(name, age_years, size, photo, story=story)
    for value in personality:
        dog_tags.create(dog_id, "personality", value)
    for value in traits:
        dog_tags.create(dog_id, "trait", value)
    return dog_id


def seed():
    """Fill the tables with sample dogs and adoption requests."""
    for english, bulgarian in SAMPLE_WORDS.items():
        dog_words.upsert(english, bulgarian)

    bruno_id = add_dog(
        "Bruno",
        3,
        "Large",
        "img/dogs/bruno.svg",
        ["Playful", "Gentle"],
        ["Good with children", "Loves long walks"],
        "Bruno came to us with more energy than the whole shelter put together. "
        "He loves long walks, meeting people and being the centre of attention. "
        "With a family who likes the outdoors and a bit of daily play, he would be "
        "in his element.",
    )
    add_dog(
        "Luna",
        2,
        "Medium",
        "img/dogs/luna.svg",
        ["Calm", "Affectionate"],
        ["House-trained", "Good with cats"],
        "Luna is the calm one. She likes a quiet corner, a warm lap and the sound "
        "of a kettle. She came to us after her family moved abroad, and she is ready "
        "to settle into a peaceful home with someone who enjoys gentle company.",
    )
    add_dog(
        "Max",
        5,
        "Large",
        "img/dogs/max.svg",
        ["Calm", "Loyal"],
        ["House-trained", "Quiet"],
        "Max is a steady, loyal companion who has clearly been someone's best "
        "friend before. He walks well on the lead, is house-trained and mostly asks "
        "for a comfortable spot and a kind word.",
    )
    add_dog(
        "Bella",
        1,
        "Small",
        "img/dogs/bella.svg",
        ["Energetic", "Curious"],
        ["Loves toys", "Needs a garden"],
        "Bella is barely out of puppyhood and sees the whole world as a toy. She is "
        "curious, quick to learn and full of ideas about what to chew next. She needs "
        "a garden and a person with patience and a sense of humour.",
    )
    add_dog(
        "Rocky",
        4,
        "Medium",
        "img/dogs/rocky.svg",
        ["Shy", "Gentle"],
        ["Needs a quiet home", "Good with other dogs"],
        "Rocky takes his time with new people. Once he trusts you, he is gentle and "
        "quietly devoted. He came from a noisy home and would do best somewhere calm, "
        "ideally with another friendly dog to show him the ropes.",
    )
    daisy_id = add_dog(
        "Daisy",
        6,
        "Small",
        "img/dogs/daisy.svg",
        ["Affectionate", "Calm"],
        ["House-trained", "Loves cuddles"],
        "Daisy is a gentle older lady who has spent her life being someone's shadow. "
        "She loves cuddles, short walks and being near the people she loves. A quieter "
        "home with plenty of sofa time would make her very happy.",
    )

    bruno_request_id = adoption_requests.create(
        bruno_id, "Sample Person", "0000000000", "sample@example.com"
    )
    adoption_requests.create(
        daisy_id, "Another Sample", "0000000001", "another@example.com"
    )
    adoption_requests.save_reply(
        bruno_request_id,
        "About Bruno - Lend a Paw",
        "Hello Sample Person,\n\n"
        "Thank you for your interest in adopting Bruno. He is a lively, friendly "
        "dog and we would be glad to arrange a meeting. When would be a good time "
        "for you?\n\nBest wishes,\nThe Lend a Paw team",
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
