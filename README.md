[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b)

# The Easiest Bounty in the World — one word

Entry for [make.fun's "The Easiest Bounty in the World"](https://make.fun/bounty/u-pad1221-the-easiest-bounty-in-the-world-e131fe1b) ($2.10, split over the top 10).

The bounty asks for exactly one word — the most beautiful, funniest,
strangest, or most powerful single word — judged pairwise by an AI judge.
This entry's word is:

## defenestration

The act of throwing someone out of a window. A real dictionary word,
instantly understood with no explanation, and the rare word that lands on
four of the judge's axes at once: humour, strangeness, surprise and power,
with a vivid image (the Defenestration of Prague) behind it. The pretty-word
picks — *petrichor*, *serendipity*, *ephemeral* — are the obvious first
reach for every entrant; this is the fresh, unexpected choice.

## How it works

`main.py` (Python 3.13, stdlib only, deterministic, offline) validates the
gate itself — exactly one word, 1–280 characters — then writes the word to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`).

```sh
python3 main.py
cat /output/entry.txt   # defenestration
```

## Local grading

- Ran `main.py` twice with separate output dirs: outputs byte-identical
  (deterministic).
- Gate check: `entry.txt` is 15 bytes, UTF-8, exactly one word
  (`defenestration`), within the 1–280 character gate.

## License

MIT — see [LICENSE](LICENSE).
