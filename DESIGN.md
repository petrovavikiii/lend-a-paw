# Design: Lend a Paw

## Mood

Warm, trustworthy and clearly dog-themed. A beige page, a brown band at the top and gold type make the shelter feel like a place with a hand-painted wooden sign, not a default website. Everyday pages stay quiet; the header carries the character.

## Inspiration

- [Sinedogma / Dogma Yayın](https://sinedogma.com.tr/) — the calm, editorial way of setting a name, with small spaced links and thin rules. It started the first header draft.
- [Peri A.I. Pet Care Assistant](https://askperi.ai/) — a friendly pet brand with one strong accent and rounded controls. It suggested the pill language switch and the paw mark.
- [Shelter Dog Wait Times](https://furlyo.com/t/shelter-dog-wait-times/) — a dark band, warm accent and small uppercase links. It gave the final header its band and link treatment.

The final header keeps Design B's layout (name left, links right, language switch below on phones) with Design C's band and effects, in the team's own beige, brown and gold. Palette ids: `walnut-tan` (dark band and warm accents) and `offwhite-bottle-yellow` (one bright accent), adjusted to beige, brown and gold at the student's request. Font pairing id: `zilla` (Zilla Slab + Rethink Sans).

## Design tokens

These are the values used in the CSS variables at the top of `flask_template/static/css/style.css`.

| Token | Value | Used for |
|-------|-------|----------|
| `--color-bg` | #efe4d0 | Page background (beige) |
| `--color-surface` | #fbf6ec | Cards, list items, forms |
| `--color-text` | #3b2a1c | Normal text (dark brown) |
| `--color-primary` | #6b4a2b | Main buttons and links |
| `--color-on-primary` | #f7ecd8 | Text on primary-coloured things |
| `--color-accent` | #d9b266 | Gold details, active language, the line on top |
| `--color-muted` | #6f5b45 | Secondary lines |
| `--color-border` | #d8c8ae | Input and card borders |
| `--color-available-bg` | #e2ecd4 | "Available for adoption" badge |
| `--color-available-text` | #2f5426 | Text on the available badge |
| `--color-adopted-bg` | #e8dfd1 | "Already has a home" badge |
| `--color-adopted-text` | #5a4c3d | Text on the adopted badge |
| `--color-header-bg` | #3f2d1e | Header band (brown) |
| `--color-header-surface` | #4a3624 | Language switch ground |
| `--color-header-text` | #e6c07a | Header text (gold) |
| `--color-header-muted` | #c8a366 | Header links that are not current |
| `--color-header-border` | #5d4631 | Lines inside the header |
| `--font-body` | Rethink Sans | All text |
| `--font-heading` | Zilla Slab | Headings and the wordmark |
| `--radius` | 6px | Corner roundness |
| `--shadow` | 0 1px 3px rgb(59 42 28 / 12%) | Depth |
| `--transition` | 160ms ease | Speed of hover and small changes |

## Typography

Zilla Slab for headings and the wordmark: a warm slab serif with a workshop feel. Rethink Sans for body text, labels, forms and buttons, so long text stays plain and easy to read. Header links are small uppercase with wide spacing; the current page is marked with a gold underline. Body text stays at 16 px or more.

## Layout

The header is on every page: the name on the left with two gold paw prints, Home and Dogs on the right, and the language switch at the far right. On phones the name and links share the first row and the language switch moves to its own line below. Page content keeps the existing centred columns: 480 px for the home and forms, wider for the dogs list and one dog's page.

## Motion

Subtle. Header links draw a gold underline in 160 ms and the language switch changes its fill softly; buttons and cards keep the existing hover and press. There are no scroll animations and no automatic movement. A visitor who asks for less movement in their system gets no transitions.

## Libraries

| Library | Version | Used for | Loaded on |
|---------|---------|----------|-----------|
| GLightbox | 3.3.1 | Opening a dog's photo full screen | One dog's page |

Fonts: Zilla Slab and Rethink Sans from Google Fonts, linked in `base.html`.

## Pages

| Page | What it shows | Main action | Notes on the look |
|------|---------------|-------------|-------------------|
| Home | Who the shelter is and how adopting works | Open the dogs list | Quiet beige page with a Zilla Slab heading |
| Dogs | Every dog with photo, age, size, tags and status; filters | Open a dog or ask to adopt | Calm list; one card per dog |
| One dog | Big photo, age, size, status, story and tags | Ask to adopt | The photo leads; the story reads below |
| Adoption form | The dog and a name, phone and email form | Send request | Plain, single column |
| Staff sign-in | Email and password | Sign in | Same header, plain form |
| Admin home, dogs, add/edit dog, requests, reply | Staff tools for dogs and requests | Manage dogs and answer people | Calm and consistent with the public pages |

## Pages and sections

**Header** (designed with `/new-design`, topic `header`): a brown band with a 3 px gold line on top and a 2 px brown line below. The logo is two stepped gold paw prints (Lucide's paw-print icon, ISC licence, inlined) followed by "Lend a Paw" in Zilla Slab. Home and Dogs are small uppercase links with a gold underline on hover and on the current page. The language switch is a dark pill: the current language is gold with brown text, the other is muted gold with its flag. On phones the switch sits on its own line under the name and links.

## Extras

Icons: one paw print from [Lucide](https://lucide.dev) (ISC), drawn twice in gold as a trail. No illustrations, background images or stock photographs were added for the design; the dogs' own photos carry the colour.

## Notes for Claude

- Language of this file and of everything shown to the student: English. Code, file names and comments stay in English.
- Follow the frontend rules in `.claude/rules/` (static, javascript, templates). Colours and sizes always come from the tokens above, never hard-coded.
- Use the libraries above (same versions) before adding new ones; add any new one to the table.
- For new design ideas, run `/new-design` again: it shows 3 options in the design lab (`/design-lab`).
