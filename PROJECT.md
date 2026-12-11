# Lend a Paw

A website for a dog shelter that helps each dog find its owner, made for people who want to adopt or support the shelter.

## Who uses it

People who are looking to adopt a dog, or who want to help the shelter. They should be able to meet the dogs online without feeling pressured, and to reach out when a dog feels like a good match.

## What people can do

- Look through all the dogs, with their photo and details.
- Search the dogs by personality, size and age.
- Ask to adopt a dog by sending their name, phone and email.

## What it remembers

- Each dog: personality types, traits, photo, age, size and whether it is available.
- Each adoption request: the person's name, phone and email, and which dog it is about.

## First version

The home page that introduces the shelter and its cause, plus a separate page showing all the dogs with their details.

## Look and feel

Comfortable, trustworthy, easy to use and clearly dog-themed. Warm and friendly rather than corporate. The detailed colours, fonts and pictures are decided in the design interview (`/new-design`).

## Later (not now)

- A full page for each dog, with bigger photos and a longer story.
- A view where the shelter can see the adoption requests that came in.
- Ways to help beyond adopting: volunteering and donations.
- Photos of the shelter and happy adoption stories.
- A form for the shelter to add and update its own dogs.
- Accounts and logins.

## Build plan

Build one item at a time, in order. Mark an item done (`[x]`) only when it works in the browser and the tests pass.

- [x] 1. Replace the example "Hello, World" page with the shelter home page: the visitor opens the site and reads a warm introduction to Lend a Paw and its cause.
- [x] 2. A separate dogs page: the visitor sees every dog in a list with its photo, age, size, personality, traits and availability.
- [x] 3. Search on the dogs page: the visitor picks a personality, size or age and sees only the dogs that match.
- [ ] 4. Ask to adopt: the visitor clicks "Ask to adopt" on a dog, fills in their name, phone and email, and the shelter receives the request.

## Notes for Claude

- Language of this file and of everything shown to the student: English. Code, file names and comments stay in English.
- Technical design (tables, controllers, templates) is decided by Claude following `CLAUDE.md` and the rules in `.claude/rules/`. Keep explanations to the student in plain, non-technical words.
- Data model notes (fill in as the design is made): a `dog` table with name, photo, age, size, personality types, traits and availability; an `adoption_request` table with name, phone, email and the dog it refers to. Skills may be offered as a separate small table so dogs can have more than one.
