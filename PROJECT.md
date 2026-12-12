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

- Ways to help beyond adopting: volunteering and donations.
- Photos of the shelter and happy adoption stories.
- Inviting staff by email, and resetting a forgotten password.

## Build plan

Build one item at a time, in order. Mark an item done (`[x]`) only when it works in the browser and the tests pass.

- [x] 1. Replace the example "Hello, World" page with the shelter home page: the visitor opens the site and reads a warm introduction to Lend a Paw and its cause.
- [x] 2. A separate dogs page: the visitor sees every dog in a list with its photo, age, size, personality, traits and availability.
- [x] 3. Search on the dogs page: the visitor picks a personality, size or age and sees only the dogs that match.
- [x] 4. Ask to adopt: the visitor clicks "Ask to adopt" on a dog, fills in their name, phone and email, and the shelter receives the request.
- [x] 5. Staff accounts: one starter owner account, a sign-in and sign-out page, and the admin area stays locked to signed-in staff. The owner can add accounts for colleagues.
- [x] 6. Admin dogs: staff add a new dog with its photo, age, size, personality and traits; it appears on the public Dogs page.
- [x] 7. Admin dogs: staff edit an existing dog's details and mark it adopted or available again.
- [x] 8. Admin adoption requests: staff see every request with the person's name, phone, email and which dog.
- [x] 9. A page for each dog: the visitor clicks a dog's card and sees its own page with a big photo, age, size, personality, traits, status and an Ask to adopt button.
- [x] 10. A story for each dog: the shelter writes a short story in the admin add and edit forms, and the visitor reads it on the dog's page.
- [x] 11. A full-screen photo: clicking the big photo on a dog's page opens it full-screen, and closing brings the visitor back.
- [x] 12. Reply to a request: staff open an adoption request and write a subject and message (with a friendly suggested text), and saving keeps a copy in the app and marks the request "Replied".
- [x] 13. Send the saved reply: a button on the request opens the staff member's email app with the person's address, the saved subject and message ready to send.
- [x] 14. Language switch: a header control with a small flag icon for English and Български, starting from the visitor's browser language and remembering the choice, with the home page and shared navigation in both languages.
- [x] 15. Translated dogs pages: the dogs list, filters, each dog's profile and the adoption form, including their labels and messages, in both languages.
- [x] 16. Translated admin pages: sign-in, admin home, the dog forms, adoption requests and their messages, in both languages.
- [x] 17. A shared Bulgarian word list for personality types and traits: common words translate automatically (Playful → Игриво), and staff can add or correct words in one place; the dogs list, filters, dog page and admin lists follow it.
- [x] 18. Bulgarian dog names: when the visitor chooses Bulgarian, each dog's name is written in Cyrillic automatically (Daisy → Дейзи).
- [ ] 19. Bulgarian dog stories: each dog gets a Bulgarian story written in the admin add and edit forms, shown when the visitor chooses Bulgarian.

## Notes for Claude

- Language of this file and of everything shown to the student: English. Code, file names and comments stay in English.
- Technical design (tables, controllers, templates) is decided by Claude following `CLAUDE.md` and the rules in `.claude/rules/`. Keep explanations to the student in plain, non-technical words.
- Data model notes (fill in as the design is made): a `dog` table with name, photo, age, size, personality types, traits, a short story (English and Bulgarian) and availability; a shared word table maps English personality types and traits to Bulgarian, so staff can correct them in one place; dog names are spelled in Cyrillic automatically when the visitor chooses Bulgarian; an `adoption_request` table with name, phone, email, the dog it refers to, and the saved reply (subject, message and a replied mark); a `staff` table with email and a safely hashed password, starting with one owner account. Skills may be offered as a separate small table so dogs can have more than one.
