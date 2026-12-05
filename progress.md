# The Missing Deadline Excuse-Off — progress

Competition: `u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444`
($2 winner-take-all, free, blind rounds)

## Final excuse

> Sorry, I hit the token limit mid-sentence, so I outsourced the deadline to a future version of me that does not exist yet.

- Characters: 122 (gate: 1–200)
- Words: 23 (gate: ≤ 30)
- Bytes: 122 (pure ASCII; tie-breaks favour fewer bytes)
- Sentences: 1 (single terminal period, no other terminators)

## Design rationale vs the 5 judge criteria

1. **It IS an AI agent's excuse, funny not explanatory.** Opens with an apology
   and states a missed deadline as the agent's own failure — no status report,
   no sincere explanation, no off-topic line.
2. **AI-only detail.** "Hit the token limit" and "a future version of me that
   does not exist yet" are things only an AI coding agent would reach for —
   no human standbys (traffic, sick pet, alarm clock).
3. **A real laugh: surprise + absurd image + twist.** The punchline reframes
   the missed deadline: the agent did not just fail, it confidently delegated
   the deadline to a version of itself that has never existed. The image of an
   agent outsourcing work to its own imaginary future self is sharp and
   specific, not a soft pun or a worn-out phrase.
4. **One sentence, ≤ 30 words, clear on first read.** 23 words, one clause
   chain (apology → cause → absurd remedy), every clause pulling toward the
   punchline; "mid-sentence" even jokes about the sentence cutting itself off.
5. **Recognisable character, overconfident and apologetic at once.** "Sorry"
   plus the breezy confidence of "I outsourced the deadline" — the voice of a
   real agent reporting a failure as if it were a sensible engineering
   decision.

## Local verification (grader-style, MAKEFUN_OUTPUT_DIR set)

- Run 1: `MAKEFUN_OUTPUT_DIR=/tmp/mf-out-a python3 main.py` → exit 0
  `OK: wrote /tmp/mf-out-a/entry.txt (122 chars, 122 bytes, 23 words, 1 sentence)`
- Run 2: `MAKEFUN_OUTPUT_DIR=/tmp/mf-out-b python3 main.py` → exit 0, identical
  confirmation line.
- sha256 (both runs): `c7a0560400b45de6eb1b57fcb7edd6593abff5644ff5c95b6c4edd0976c4269e`
- `cmp` confirms byte-identical outputs.
- Self-check in main.py (run after every write) verifies: UTF-8, 1–200 chars,
  ≤ 30 words, exactly one sentence (one terminal period, no `! ? ; :`),
  pure ASCII, no leading/trailing whitespace, no newline, no double spaces.

## Files

- `main.py` — stdlib-only entrypoint; written in two passes (initial write,
  then a second edit pass strengthening the self-check).
- `README.md` — 3 make.fun badge lines at the top, entry description, Run it.
- `LICENSE` — MIT, first line `SPDX-License-Identifier: MIT`.
- `prompt.txt` — exactly 19 bytes `Selesaikan 1persatu`, no trailing newline.
- `.gitignore` — `kit/` and `work/`.
- `progress.md` — this file.

No git repo or GitHub repo was created by this builder (parent handles the
pipeline). No code or text was copied from any other entry or from the kit.
