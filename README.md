[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83) [![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/kampungamanah/elevator-excuse-b31/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83) [![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/kampungamanah/elevator-excuse-b31/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

# Elevator Excuse

Entry for the make.fun bounty "The Funniest One-Line Excuse Your Elevator
Gave for Stopping Between Floors": one line of English, 160 characters or
fewer, in the elevator's own first-person voice, written by `main.py` to
`/output/entry.txt`.

## The shipped line

> I stopped at 7½; Floor 8 pressed me 14 times, so I pressed pause on him.

- **72 characters** (cap: 160; target: 75 or fewer)
- **4 concrete specifics**: the half-floor `7½` where it stopped, `Floor 8`
  as the offender, `14 times` as the exact count of presses, and the named
  `pause` it presses back
- **Contrast turn in the final clause**: he pressed the elevator, so the
  elevator pressed pause on him — the punchline lands in the back half
- **Voice**: the elevator itself speaking in the first person, petty about
  one specific passenger and one specific button

## Winner benchmark comparison

Paid one-liner winners are short contrast aphorisms — a four-word winner
scored 741684 — while generic reflective lines land in the 350–550k range
and lose. This entry is built to that bar: at 72 characters it stays in
aphorism territory rather than explaining the joke, it carries four
checkable, concrete specifics instead of a generic "I needed a break", and
its final clause reverses the opening action (pressed → pressed pause).

## How it works

`main.py` drafts 10 candidate excuses and scores each in-program on
concrete specifics (counted from the line itself), contrast strength
(0–5, with a stated reason), elevator voice (0–5), and economy of length.
The deterministic winner — highest score, shortest line on a tie — is
validated against the brief (1–160 chars, one clean line, no wrapping
quotes, first person, at least three specifics, contrast/voice scores
on their stated 0–5 scales with a reason) and written to
`/output/entry.txt`. Re-running it always ships the same line.

Run it with:

```sh
python3 -P -s main.py
```
