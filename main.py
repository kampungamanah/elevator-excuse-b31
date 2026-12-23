"""One-line excuse from an elevator stopped between floors.

Winner benchmark (paid one-liner pattern): short contrast aphorisms win;
generic reflective lines lose.  This entry therefore drafts ten candidates,
scores each in-program on concrete specifics, a late contrast turn, the
elevator's own first-person machine voice, and economy of length, then
ships the deterministic winner to /output/entry.txt.
"""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    line: str
    specifics: tuple[str, ...]
    contrast: int  # 0-5: strength of the turn in the final clause
    contrast_reason: str
    voice: int  # 0-5: how convincingly the elevator itself is speaking


CANDIDATES: tuple[Candidate, ...] = (
    Candidate(
        line="I stopped at 7½; Floor 8 pressed me 14 times, so I pressed pause on him.",
        specifics=("7½", "Floor 8", "14 times", "pause"),
        contrast=5,
        contrast_reason="he pressed the elevator, so the elevator pressed pause back",
        voice=5,
    ),
    Candidate(
        line="I hid at 4½: the 8:03 man kicks my doors, then whispers, 'Hurry.'",
        specifics=("4½", "8:03", "kicks my doors"),
        contrast=5,
        contrast_reason="violent kicking collapses into a whispered hurry",
        voice=4,
    ),
    Candidate(
        line="I froze at 3½—6 jabbed all 12 buttons, so I chose the floor with no button.",
        specifics=("3½", "6", "12 buttons"),
        contrast=5,
        contrast_reason="every button jabbed, so it picks the spot with none",
        voice=5,
    ),
    Candidate(
        line="I stopped at 9½; 10 licked my alarm twice, and even I have standards.",
        specifics=("9½", "10", "alarm", "twice"),
        contrast=4,
        contrast_reason="a licked alarm meets a machine claiming standards",
        voice=4,
    ),
    Candidate(
        line="I hid between 4 and 5 from the 8:03 briefcase that kicks me hello.",
        specifics=("4", "5", "8:03", "briefcase"),
        contrast=4,
        contrast_reason="a greeting delivered as a kick",
        voice=4,
    ),
    Candidate(
        line="I paused at 2½ because 3's soup is leaking and I refuse to be a dumbwaiter.",
        specifics=("2½", "3", "soup", "dumbwaiter"),
        contrast=4,
        contrast_reason="passenger lift demoted, in its mind, to soup carrier",
        voice=4,
    ),
    Candidate(
        line="I stopped at 11½; the 12th-floor dog pressed me with his nose, then judged me.",
        specifics=("11½", "12th-floor", "dog", "nose"),
        contrast=4,
        contrast_reason="the dog summons the lift, then looks down on it",
        voice=3,
    ),
    Candidate(
        line="I stopped at 6½: Floor 7 punches Close like I owe him rent.",
        specifics=("6½", "Floor 7", "Close"),
        contrast=4,
        contrast_reason="a button treated like a debt collector",
        voice=5,
    ),
    Candidate(
        line="I parked at 5½; the 7:42 twins race my doors, and today I win by not arriving.",
        specifics=("5½", "7:42", "twins", "doors"),
        contrast=5,
        contrast_reason="winning a race by refusing to finish it",
        voice=4,
    ),
    Candidate(
        line="I stopped at 1½ because Lobby keeps calling me back like an ex with a key fob.",
        specifics=("1½", "Lobby", "key fob"),
        contrast=4,
        contrast_reason="a recall button recast as a clingy ex",
        voice=3,
    ),
)


def economy(line: str) -> float:
    """Reward brevity: full marks at 60 chars, fading to zero at 110."""
    return max(0.0, min(5.0, (110 - len(line)) / 10.0))


def score(candidate: Candidate) -> float:
    """Specifics and the late turn carry the most weight, per the brief."""
    return (
        2.0 * len(candidate.specifics)
        + 2.0 * candidate.contrast
        + 1.5 * candidate.voice
        + economy(candidate.line)
    )


def validate(candidate: Candidate) -> None:
    line = candidate.line
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    assert "\n" not in line and line == line.strip(), "exactly one clean line"
    assert not (line.startswith('"') and line.endswith('"')), "no wrapping quotes"
    assert line.startswith("I "), "the elevator speaks in the first person"
    assert len(candidate.specifics) >= 3, "at least three concrete specifics"
    for specific in candidate.specifics:
        assert specific in line, f"specific {specific!r} missing from its line"
    # Scoring notes must stay on their stated 0-5 scales, with a reason,
    # so the printed score can never silently drift off-scale.
    assert 0 <= candidate.contrast <= 5, "contrast must be scored 0-5"
    assert 0 <= candidate.voice <= 5, "voice must be scored 0-5"
    assert candidate.contrast_reason.strip(), "contrast needs a stated reason"


def choose() -> Candidate:
    for candidate in CANDIDATES:
        validate(candidate)
    # Deterministic: highest score, then shortest line, then draft order.
    return max(
        enumerate(CANDIDATES),
        key=lambda pair: (score(pair[1]), -len(pair[1].line), -pair[0]),
    )[1]


def ranked() -> list[Candidate]:
    """All candidates, best first, with the same deterministic tie-breaks."""
    for candidate in CANDIDATES:
        validate(candidate)
    return [
        candidate
        for _, candidate in sorted(
            enumerate(CANDIDATES),
            key=lambda pair: (-score(pair[1]), len(pair[1].line), pair[0]),
        )
    ]


def main() -> None:
    winner = choose()
    assert ranked()[0] is winner, "choose() and ranked() must agree"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(winner.line)
    print(winner.line)
    print(
        f"chars={len(winner.line)} specifics={len(winner.specifics)} "
        f"contrast={winner.contrast}/5 ({winner.contrast_reason}) "
        f"voice={winner.voice}/5 economy={economy(winner.line):.1f}/5 "
        f"score={score(winner):.1f}"
    )
    for place, runner_up in enumerate(ranked()[1:3], start=2):
        print(f"runner-up {place}: score={score(runner_up):.1f} {runner_up.line}")


if __name__ == "__main__":
    main()
