-- The shape of our database. Run it with `--app flask_template init-db`.
-- Changing a table means running init-db again, which wipes all data;
-- `seed-db` then fills the empty tables with sample data.

DROP TABLE IF EXISTS staff;
DROP TABLE IF EXISTS adoption_request;
DROP TABLE IF EXISTS dog_tag;
DROP TABLE IF EXISTS dog_word;
DROP TABLE IF EXISTS dog;

-- One row per dog in the shelter.
CREATE TABLE dog (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age_years INTEGER NOT NULL,
    size TEXT NOT NULL,                 -- Small, Medium or Large
    photo TEXT NOT NULL DEFAULT '',     -- path inside static/, e.g. img/dogs/bruno.svg
    available INTEGER NOT NULL DEFAULT 1,
    story TEXT NOT NULL DEFAULT ''      -- a few friendly lines shown on the dog's page
);

-- The Bulgarian words for personality types and traits.
-- english is the word staff type on a dog; bulgarian is what Bulgarian visitors read.
CREATE TABLE dog_word (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    english TEXT NOT NULL UNIQUE COLLATE NOCASE,
    bulgarian TEXT NOT NULL
);

-- Personality types and traits, any number per dog.
-- kind is either 'personality' or 'trait'; value is the word itself.
CREATE TABLE dog_tag (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dog_id INTEGER NOT NULL,
    kind TEXT NOT NULL,
    value TEXT NOT NULL
);

-- One row per person asking to adopt a dog.
CREATE TABLE adoption_request (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    dog_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    phone TEXT NOT NULL,
    email TEXT NOT NULL,
    reply_subject TEXT NOT NULL DEFAULT '',
    reply_body TEXT NOT NULL DEFAULT '',
    replied INTEGER NOT NULL DEFAULT 0
);

-- People who can sign in to the shelter's admin area.
-- password_hash holds a scrambled password, never the password itself.
CREATE TABLE staff (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    is_owner INTEGER NOT NULL DEFAULT 0
);
