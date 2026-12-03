#!/usr/bin/env python3
"""Write the single-word entry for make.fun's
"The Easiest Bounty in the World" to /output/entry.txt.

Word choice -- judged against the brief's criteria, most important first
(exactly one word; lands in one breath via beauty/humour/strangeness/
power/surprise; not flat; fresh, not the obvious first reach; stands
alone with no context):

  defenestration  -- CHOSEN. A real dictionary word, instantly understood
                     with no explanation, and the only candidate that
                     scores on four axes at once: humour, strangeness,
                     surprise and power, with a vivid image (throwing
                     someone out of a window; the Defenestration of
                     Prague) behind it. Fun to say, impossible to forget.
  ineffable       -- strong runner-up: "too great for words" is a witty
                     meta-pick, but abstract -- no visceral image, so it
                     lands softer in one breath than defenestration.
  petrichor       -- beautiful, but the single most predictable pick in
                     the field; duplicates share one rate and the earlier
                     receipt wins. Beauty only, no humour or surprise.
  serendipity     -- beautiful, but a cliche "best word" list staple.
  syzygy          -- strange and cosmic, gorgeous sound, but obscure:
                     most readers need the definition, so it fails
                     "stands alone, needs no explanation".
  limerence       -- beautiful and strange, but obscure and narrow.
  apricity        -- lovely and rare, but obscure; needs explanation.
  kakistocracy    -- funny and topical, but its humour leans on
                     current-affairs context instead of standing alone.
  sonder          -- a neologism, not a dictionary word; risky under
                     criterion 1 ("something that is not a word at all
                     loses to any real single word").
  floccinaucinihilipilification -- a length gimmick; length does not
                     count, and as a word it carries no feeling.

Stdlib only, deterministic, offline. Writes to $MAKEFUN_OUTPUT_DIR
(default /output). The program validates the gate itself before writing:
exactly one word, 1-280 characters, not only whitespace.
"""

import os

WORD = "defenestration"


def validate(word: str) -> None:
    """Enforce the competition gate: exactly one word, 1-280 chars."""
    if not (1 <= len(word) <= 280):
        raise ValueError(f"entry must be 1-280 chars, got {len(word)}")
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if len(word.split()) != 1:
        raise ValueError(f"entry must be exactly one word, got {word!r}")


def main() -> None:
    validate(WORD)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD + "\n")


if __name__ == "__main__":
    main()
