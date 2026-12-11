-- The shape of our database. Run it with `--app flask_template init-db`.
-- Changing a table means running init-db again, which wipes all data;
-- `seed-db` then fills the empty tables with sample data.

DROP TABLE IF EXISTS adoption_request;
DROP TABLE IF EXISTS dog_tag;
DROP TABLE IF EXISTS dog;

-- One row per dog in the shelter.
CREATE TABLE dog (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age_years INTEGER NOT NULL,
    size TEXT NOT NULL,                 -- Small, Medium or Large
    photo TEXT NOT NULL DEFAULT '',     -- path inside static/, e.g. img/dogs/bruno.svg
    available INTEGER NOT NULL DEFAULT 1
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
    email TEXT NOT NULL
);
