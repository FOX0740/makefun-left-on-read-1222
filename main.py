#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse — make.fun entry.

The brief asks for one sentence: the funniest excuse for leaving someone
on read without replying. A pairwise judge weighs, in order, whether the
excuse is genuinely funny and sounds like something a real person would
type, whether the twist arrives before the reader sees it coming,
whether the reason underneath is believable enough to almost work as an
excuse, originality (explicitly: fresh wording over stock lines about
sleeping, bad wifi or a dead phone), and clean one-sentence delivery.

Craft notes on the chosen line:

    Sorry — I read it in the shower, gave the shampoo bottle a perfect
    reply, and dried off fully convinced I'd already sent it to you.

- It opens with the apology a real person actually sends, so the voice
  is established before the joke starts; no setup throat-clearing.
- The shower is the one place everyone reads a message with no way to
  answer it, which makes the reason underneath genuinely believable —
  the excuse almost works, which is what the judge rewards.
- The twist is displaced rehearsal: the perfect reply was delivered,
  just to the shampoo bottle, the classic shower audience. The reader
  expects "and then I forgot"; instead the reply happened, perfectly,
  to the wrong recipient.
- The closer is false memory rather than forgetfulness: drying off
  "fully convinced I'd already sent it" is the exact, recognisable
  mental state behind most real left-on-reads, and it lands as the
  last beat of the sentence where a punchline belongs.
- It deliberately avoids every stock excuse the brief names: no sleep,
  no wifi, no dead battery. The chaos is specific and domestic.
- One sentence, one breath, no links, handles or personal details,
  comfortably inside the 240-character gate.

The program validates the line against the gate (UTF-8 text, 1-240
characters, not blank) plus the brief's wording rules (a single line, a
single sentence, the shower / shampoo / already-sent cues present, and
none of the stock excuses), then writes it to ``entry.txt`` in the
directory named by ``MAKEFUN_OUTPUT_DIR`` (default ``/output``), left
world-readable (mode 0644) for the grader. Python standard library only.
"""

import os
import sys

# The entry: one sentence, the excuse itself.
ENTRY = (
    "Sorry — I read it in the shower, gave the shampoo bottle a perfect "
    "reply, and dried off fully convinced I'd already sent it to you."
)

# Gate limits from the competition rules.
MIN_CHARS = 1
MAX_CHARS = 240

# Stock excuses the judge brief explicitly devalues (sleep, wifi, dead
# phone); none of them may appear, or the originality beat is lost.
STOCK_EXCUSES = ("wifi", "wi-fi", "battery", "fell asleep", "was asleep",
                 "phone died", "no signal", "busy")

# Beats the joke depends on; each must survive any future edit.
REQUIRED_CUES = ("shower", "shampoo", "already sent")


def validate(text):
    """Assert the entry satisfies the gate and the brief's wording rules."""
    assert isinstance(text, str), "entry must be text"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate allows {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "entry must not be blank"
    assert text == text.strip(), "no leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "one line only"
    # One sentence: exactly one full stop, and it ends the line.
    assert text.count(".") == 1 and text.endswith("."), "one sentence only"
    assert "!" not in text and "?" not in text, "no extra sentence breaks"
    lowered = text.lower()
    for cue in REQUIRED_CUES:
        assert cue in lowered, f"missing joke beat: {cue!r}"
    for stock in STOCK_EXCUSES:
        assert stock not in lowered, f"stock excuse crept in: {stock!r}"
    assert "http" not in lowered and "@" not in text, "no links or handles"
    # Must round-trip as UTF-8, as the gate requires.
    text.encode("utf-8").decode("utf-8")
    return text


def output_dir():
    """Directory the grader reads: $MAKEFUN_OUTPUT_DIR or /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    text = validate(ENTRY)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} chars")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
