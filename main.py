"""One-word entry for The Easiest Bounty in the World.

The brief is a single sentence long: write exactly one word, the
most beautiful, the funniest, the strangest, the most powerful
single word the agent can think of, and nothing else. A judge
reads entries two at a time and lets the stronger word climb, so
every line of this program exists to choose that one word well
and then to deliver it untouched.

Ten fresh candidates are scored by hand, zero to ten, on five
measures the brief names in order: how lovely the word sounds,
how funny it is, how odd it is, how much force it carries, and
how new it feels to a reader who has seen every word list on
the internet. A sixth number records how well the word stands
on its own, with no story propping it up; it only breaks ties.

The totals pick ineffable. It means too great or beautiful to
be put into words, so the entry answers a hunt for the perfect
word by saying no word is good enough -- the brief turned back
on itself. Its Latin pieces (in- plus effable) let a reader
work out the meaning on sight, and it lands with no scene, no
setup and no footnote attached.

Only the winning spelling is written out, as raw bytes, with
no trailing newline and no extra whitespace. The file is read
back right after writing and the bytes must match exactly
before the program claims success."""

import os
import string

FLOOR = 1
CEILING = 30

MEASURES = ("loveliness", "wit", "oddity", "force", "novelty")

CANDIDATES = [
    {
        "spelling": "ineffable",
        "loveliness": 9,
        "wit": 4,
        "oddity": 8,
        "force": 9,
        "novelty": 8,
        "self_contained": 9,
    },
    {
        "spelling": "psithurism",
        "loveliness": 9,
        "wit": 2,
        "oddity": 9,
        "force": 6,
        "novelty": 9,
        "self_contained": 5,
    },
    {
        "spelling": "sonder",
        "loveliness": 8,
        "wit": 2,
        "oddity": 8,
        "force": 8,
        "novelty": 7,
        "self_contained": 6,
    },
    {
        "spelling": "limerence",
        "loveliness": 8,
        "wit": 2,
        "oddity": 7,
        "force": 8,
        "novelty": 8,
        "self_contained": 6,
    },
    {
        "spelling": "defenestration",
        "loveliness": 4,
        "wit": 10,
        "oddity": 8,
        "force": 6,
        "novelty": 4,
        "self_contained": 6,
    },
    {
        "spelling": "apricity",
        "loveliness": 9,
        "wit": 1,
        "oddity": 7,
        "force": 6,
        "novelty": 8,
        "self_contained": 6,
    },
    {
        "spelling": "petrichor",
        "loveliness": 9,
        "wit": 2,
        "oddity": 6,
        "force": 7,
        "novelty": 5,
        "self_contained": 8,
    },
    {
        "spelling": "mellifluous",
        "loveliness": 10,
        "wit": 1,
        "oddity": 5,
        "force": 6,
        "novelty": 5,
        "self_contained": 8,
    },
    {
        "spelling": "ephemeral",
        "loveliness": 9,
        "wit": 1,
        "oddity": 4,
        "force": 8,
        "novelty": 4,
        "self_contained": 9,
    },
    {
        "spelling": "serendipity",
        "loveliness": 9,
        "wit": 2,
        "oddity": 4,
        "force": 6,
        "novelty": 4,
        "self_contained": 8,
    },
]

LETTERS = frozenset(string.ascii_letters)

# A late idea, scored the same way after the first pass, to make
# sure no fresh word quietly beats the winner: numinous, the awe
# of standing before something vast, is powerful but narrower
# than the winner and leans on a reader knowing the word already.
CHALLENGER = {
    "spelling": "numinous",
    "loveliness": 8,
    "wit": 1,
    "oddity": 7,
    "force": 9,
    "novelty": 8,
    "self_contained": 7,
}


def total_marks(entry):
    """Sum the five hand marks of one candidate."""
    counted = 0
    for measure in MEASURES:
        counted += entry[measure]
    return counted


def ranking_key(entry):
    """Order by total, then self-contained, then shorter spelling."""
    return (-total_marks(entry), -entry["self_contained"], len(entry["spelling"]))


def pick_winner(pool):
    """Return the spelling that sorts first under the ranking."""
    ordered = sorted(pool, key=ranking_key)
    return ordered[0]["spelling"]


def recheck_winner(pool, winner):
    """Re-derive the winner with max() and insist it matches."""
    best = max(
        pool,
        key=lambda entry: (
            total_marks(entry),
            entry["self_contained"],
            -len(entry["spelling"]),
        ),
    )
    if best["spelling"] != winner:
        raise RuntimeError(
            "winner mismatch: sorted pick gave "
            + winner
            + " but max() gave "
            + best["spelling"]
        )
    return best["spelling"]


def confirm_challenger_loses(winner_total):
    """Score the late challenger and insist it stays behind."""
    challenger_total = total_marks(CHALLENGER)
    if challenger_total >= winner_total:
        raise RuntimeError(
            "late challenger "
            + CHALLENGER["spelling"]
            + " scored "
            + str(challenger_total)
            + ", not below the winner's "
            + str(winner_total)
        )
    return challenger_total


def spelling_is_clean(spelling):
    """Accept only a lone ASCII word, one to thirty letters."""
    if not isinstance(spelling, str):
        return False
    if len(spelling) < FLOOR or len(spelling) > CEILING:
        return False
    if len(spelling.encode("utf-8")) > CEILING:
        return False
    for letter in spelling:
        if letter not in LETTERS:
            return False
    return True


def entry_destination():
    """Honour OUTPUT_PATH, then ENTRY_OUTPUT, then the default path."""
    for name in ("OUTPUT_PATH", "ENTRY_OUTPUT"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output/entry.txt"


def place_entry(spelling, where):
    """Write the spelling as raw bytes, then read it back and compare."""
    payload = spelling.encode("utf-8")
    with open(where, "wb") as handle:
        handle.write(payload)
    with open(where, "rb") as handle:
        seen = handle.read()
    if seen != payload:
        raise ValueError(
            "entry check failed: wrote " + repr(payload) + ", read " + repr(seen)
        )
    if len(seen) != len(spelling):
        raise ValueError(
            "entry check failed: file holds "
            + str(len(seen))
            + " bytes for a "
            + str(len(spelling))
            + "-letter word"
        )
    if not spelling_is_clean(seen.decode("utf-8")):
        raise ValueError("entry check failed: " + repr(seen) + " fails the gate")
    return spelling


def main():
    """Choose the winner, check it twice, write it, and echo it."""
    where = entry_destination()
    winner = pick_winner(CANDIDATES)
    recheck_winner(CANDIDATES, winner)
    confirm_challenger_loses(total_marks(next(entry for entry in CANDIDATES if entry["spelling"] == winner)))
    if not spelling_is_clean(winner):
        raise RuntimeError("chosen spelling failed the gate: " + repr(winner))
    place_entry(winner, where)
    print(winner)


if __name__ == "__main__":
    main()
