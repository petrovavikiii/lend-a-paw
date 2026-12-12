"""Spell Latin dog names in Cyrillic for visitors reading in Bulgarian.

English spelling is irregular, so a few common names keep their usual Bulgarian
form; every other name is spelled with simple sound rules. The rules are a good
guess, not a dictionary, so a very unusual name can come out differently from
what its owner would write.
"""

import re

# Common shelter names whose Bulgarian spelling does not follow the rules.
KNOWN_NAMES = {
    "bella": "Бела",
    "bruno": "Бруно",
    "daisy": "Дейзи",
    "dobby": "Доби",
    "luna": "Луна",
    "maddie": "Мади",
    "max": "Макс",
    "rocky": "Роки",
}

# Letter groups that make one Bulgarian sound. Longest first.
_DIGRAPHS = (
    ("shch", "щ"),
    ("sch", "ш"),
    ("tch", "ч"),
    ("ch", "ч"),
    ("sh", "ш"),
    ("th", "т"),
    ("ph", "ф"),
    ("ck", "к"),
    ("qu", "кв"),
    ("wh", "у"),
    ("oo", "у"),
    ("ee", "и"),
    ("ea", "и"),
    ("ai", "ей"),
    ("ay", "ей"),
    ("ey", "ей"),
    ("oy", "ой"),
    ("oi", "ой"),
    ("ou", "у"),
    ("ow", "оу"),
    ("au", "ау"),
    ("ew", "ю"),
    ("ie", "ие"),
    ("ya", "я"),
    ("yu", "ю"),
    ("yo", "йо"),
    ("ye", "е"),
)

_SINGLE = {
    "a": "а",
    "b": "б",
    "d": "д",
    "e": "е",
    "f": "ф",
    "g": "г",
    "h": "х",
    "i": "и",
    "j": "дж",
    "k": "к",
    "l": "л",
    "m": "м",
    "n": "н",
    "o": "о",
    "p": "п",
    "q": "к",
    "r": "р",
    "s": "с",
    "t": "т",
    "u": "у",
    "v": "в",
    "w": "у",
    "x": "кс",
    "z": "з",
}


def to_cyrillic(name):
    """The Bulgarian spelling of a dog's name, leaving Cyrillic and digits alone."""
    if not name:
        return name

    known = KNOWN_NAMES.get(name.strip().lower())
    if known:
        return known

    parts = re.split(r"([\s-]+)", name)
    return "".join(part if not part.strip() else _spell(part) for part in parts)


def _spell(word):
    """Spell one word with the sound rules, then capitalise it."""
    lower = word.lower()
    result = []
    i = 0

    while i < len(lower):
        letter = lower[i]

        if letter < "a" or letter > "z":
            result.append(letter)
            i += 1
            continue

        matched = _digraph(lower, i)
        if matched is not None:
            latin, cyrillic = matched
            result.append(cyrillic)
            i += len(latin)
            continue

        if letter == "c":
            following = lower[i + 1] if i + 1 < len(lower) else ""
            result.append("с" if following in "eiy" else "к")
            i += 1
            continue

        if letter == "y":
            if i + 1 == len(lower):
                result.append("и")
            elif i > 0 and lower[i - 1] in "aeiou":
                result.append("й")
            else:
                result.append("и")
            i += 1
            continue

        # Two of the same consonant make one sound in Bulgarian (Molly -> Моли).
        if i + 1 < len(lower) and lower[i + 1] == letter and letter not in "aeiou":
            i += 1

        result.append(_SINGLE[letter])
        i += 1

    text = "".join(result)
    return text[:1].upper() + text[1:] if text else text


def _digraph(word, start):
    """The letter group at this position, with its end-of-word change."""
    for latin, cyrillic in _DIGRAPHS:
        if word.startswith(latin, start):
            end = start + len(latin)
            if latin in ("ey", "ie") and end == len(word):
                return latin, "и"
            return latin, cyrillic
    return None
