"""Pick the single best word for The Easiest Bounty in the World.

The brief asks for exactly one word: the most beautiful, the
funniest, the strangest, the most powerful single word the agent
can think of, and nothing else. A judge model reads the entries
two at a time and the better word climbs, so the whole entry is
spent on choosing one word well.

Ten original candidates were written up and marked by hand, 0 to
10 on each of the brief's yardsticks in the order the judge
weighs them: beauty, humour, strangeness, power, and freshness.
The totals decide the winner. A tie would go to the word that
stands alone best -- the word that needs no explanation or
context to hit -- and then to the shorter spelling, so the pick
is the same on every run.

The winning word is ineffable. It means too great or beautiful
to be expressed in words, which is the one word that turns the
contest back on itself: the whole bounty is a search for a word
good enough to win, and this word says no word is good enough.
That self-reference is the surprise no other candidate carries,
its Latin roots (in- + effable) let a reader half-guess the
meaning on sight, and it needs no story, no scene and no
footnote to land. The runner-up, sonder, hits almost as hard
but only for a reader who already knows what it means; the
funniest candidate, defenestration, is the go-to word on every
"funniest word" list, so it is far less fresh than it looks.

The winning spelling is sent to the entry file with nothing
else added: no trailing newline, no extra spaces, no
punctuation, no capital letter. The file is then read back and
checked again before the program reports success, so a silent
bad write cannot slip through.
"""

from os import environ
from pathlib import Path

LOWER_BOUND = 1
UPPER_BOUND = 30

CONTENDERS = {
    # Too great for words: the contest's own paradox, in one word.
    "ineffable": {"marks": (8, 3, 7, 9, 8), "stands_alone": 9},
    # Each passerby lives a life as vivid as your own. Needs the
    # meaning explained before it lands, which costs it the top spot.
    "sonder": {"marks": (8, 2, 8, 9, 7), "stands_alone": 6},
    # The sound of wind in the trees. Lovely and rare, but most
    # readers have never met it and cannot hear it on sight.
    "psithurism": {"marks": (9, 2, 8, 6, 9), "stands_alone": 5},
    # The ache of intense infatuation. Charged and fresh, but it
    # asks the reader to know a clinical word first.
    "limerence": {"marks": (8, 2, 7, 8, 8), "stands_alone": 6},
    # The warmth of the sun in winter. Beautiful and fresh, but
    # gentle where the brief also wants power.
    "apricity": {"marks": (9, 1, 7, 6, 8), "stands_alone": 6},
    # Throwing someone out of a window. The funniest word here,
    # but it tops every "funniest word" list, so it is not fresh.
    "defenestration": {"marks": (4, 9, 7, 6, 5), "stands_alone": 6},
    # The smell of rain on dry earth. Beautiful, but the word-nerd
    # crowd's favourite answer, so the judge has seen it before.
    "petrichor": {"marks": (9, 2, 6, 7, 6), "stands_alone": 8},
    # Sweet-sounding, and it sounds like what it means. Pretty
    # rather than charged, and a familiar pick.
    "mellifluous": {"marks": (10, 1, 5, 6, 5), "stands_alone": 8},
    # Lasting a very short time. Poignant and self-evident, but
    # the first beautiful word anyone reaches for.
    "ephemeral": {"marks": (9, 1, 4, 8, 4), "stands_alone": 9},
    # A happy accident. Lovely, but the most obvious beautiful
    # word in the language, so it surprises nobody.
    "serendipity": {"marks": (9, 2, 4, 6, 4), "stands_alone": 8},
}  # end of the ten contenders


def add_marks(marks):
    """Add the five hand marks together into one tally."""
    tally = 0
    for mark in marks:
        tally += mark
    return tally


def passes_gate(text):
    """Check one spelling against the entry gate: a lone word of
    plain ASCII letters, between one and thirty characters, with
    no stray whitespace around it and no punctuation or digits
    inside. The ASCII-only rule matters because isalpha alone
    would also accept accented letters, and the byte-length check
    keeps the thirty-character ceiling honest for any multi-byte
    spelling."""
    if type(text) is not str:
        return False  # only a real string can be a word
    if len(text) < LOWER_BOUND or len(text) > UPPER_BOUND:
        return False  # outside the one-to-thirty window
    if text.strip() != text:
        return False  # stray whitespace around the spelling
    if not text.isascii():
        return False  # accented letters are not plain letters here
    if len(text.encode("utf-8")) > UPPER_BOUND:
        return False  # too many bytes even if few characters
    return text.isalpha() and all("a" <= ch <= "z" or "A" <= ch <= "Z" for ch in text)


def choose_best(contenders):
    """Walk the table once, keeping the strongest spelling seen
    so far under the tally, stands-alone, then length ordering."""
    champion = None
    champion_key = None
    for spelling, detail in contenders.items():
        tally = add_marks(detail["marks"])
        ordering = (-tally, -detail["stands_alone"], len(spelling))
        if champion_key is None or ordering < champion_key:
            champion = spelling
            champion_key = ordering
    return champion


def emit_entry(chosen, destination):
    """Drop the spelling into the entry file, then read the file
    back and insist the bytes match before calling it done."""
    target = Path(destination)
    if target.parent != Path("."):
        target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(chosen, encoding="utf-8")
    roundtrip = target.read_text(encoding="utf-8")
    if roundtrip != chosen or not passes_gate(roundtrip):
        raise ValueError(f"entry check failed: wrote {chosen!r}, read {roundtrip!r}")
    return roundtrip


def run():
    """Pick the winner, gate it, write it, and echo it."""
    destination = environ.get("OUTPUT_PATH", "/output/entry.txt")
    chosen = choose_best(CONTENDERS)
    if not passes_gate(chosen):
        raise RuntimeError(f"chosen spelling failed the gate: {chosen!r}")
    emit_entry(chosen, destination)
    print(chosen)


if __name__ == '__main__':
    run()
