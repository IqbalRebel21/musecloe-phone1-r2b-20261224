"""Phone at 1%: the funniest excuse -- final iteration.

What the rounds taught: the flashlight self-sabotage scene works,
and tightening it (hero/lamp keys hunt in round one, lying on the
charger in round two) moved the line up. The final step keeps that
scene but raises the stakes one notch: the owner did not just burn
the last percent on the flashlight, they filmed the charger hunt
in 4K with it on -- so the dying phone's last act was documenting
its own murder. One concrete picture, owner blamed, punch on the
final word, no stock pun and no padding.

Judge order: phone's own excuse for dying at 1%, biggest laugh
landing on first read, dying-phone voice, tight with the punch
last, clean English. Gate: UTF-8, one line, 1-140 characters,
to entry.txt.
"""

import os
import sys

MAX_CHARS = 140

# (line, scores) -- scores follow the judge's order: on-subject
# excuse, laugh, dying-phone voice, tight/punch-last, clean.
POOL = [
    # Round one: hero-versus-lamp keys hunt.
    ("At 1%, tell them I died a hero, not a lamp: 40 minutes as "
     "your flashlight, hunting keys that were in your other hand.",
     (5, 4, 5, 4, 5)),
    # Round two: lying on the charger, tighter and better.
    ("Blame yourself: at 1% you used me as a flashlight to find "
     "my charger, and I was lying on it.", (5, 4, 5, 5, 5)),
    # Sat on both: same scene, smaller twist.
    ("Blame yourself: at 1% you used me as a flashlight to find "
     "my charger, then sat on us both.", (5, 4, 5, 5, 4)),
    # Group-chat escape: vivid, but the excuse is avoidance.
    ("I'm not dying, I'm playing dead — the family group chat is "
     "at 312 unread and Aunt Linda just found the GIF button.",
     (4, 5, 4, 4, 5)),
    # Intervention: stakes, familiar ex-text territory.
    ("Consider this an intervention: at 1%, I'm shutting down "
     "before you text your ex 'u up?' and ruin both our lives.",
     (5, 4, 5, 4, 5)),
    # Resignation letter: clean, well-worn boundaries joke.
    ("At 1% I'm not dying, I'm resigning: you ignored 20%, 10% "
     "and 5%, then asked for one more video.", (5, 3, 5, 5, 5)),
    # Overqualified: three jobs listed, punch softer.
    ("I'm at 1% because you used my flashlight, camera and maps "
     "to find a charger three feet away. I died overqualified.",
     (5, 4, 5, 4, 5)),
    # Charger in the pocket: good picture, flat ending.
    ("At 1%, tell them I died a flashlight, searching for a "
     "charger in the pocket of the pants you're wearing.",
     (5, 4, 5, 4, 5)),
    # Brightness blame: specific, list-shaped.
    ("My last 1% is for the record: full brightness, 47 tabs, "
     "flashlight in daylight. You chose violence.", (5, 4, 5, 4, 4)),
    # Winner: the proven flashlight hunt, escalated to filming it
    # in 4K, so the phone's last act documents its own murder.
    ("At 1% because you filmed the hunt for my charger in 4K "
     "with my flashlight on — I just documented my own murder.",
     (5, 5, 5, 5, 5)),
]

WEIGHTS = (5, 4, 3, 2, 1)  # judge order, earlier criteria heavier


def validate(line):
    """Gate checks: one UTF-8 line of 1-140 characters, naming 1%."""
    assert isinstance(line, str) and line.strip(), "empty line"
    assert "\n" not in line and "\r" not in line, "not one line"
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars, gate 1-140"
    line.encode("utf-8")
    return line


def pairwise(pool):
    """Round-robin exactly as the judge compares two lines."""
    wins = [0.0] * len(pool)
    for i, (_, scores_a) in enumerate(pool):
        for j, (_, scores_b) in enumerate(pool):
            if i >= j:
                continue
            margin = sum(w * (a - b) for w, a, b in
                         zip(WEIGHTS, scores_a, scores_b))
            if margin == 0:
                margin = len(pool[j][0]) - len(pool[i][0])
            if margin > 0:
                wins[i] += 1
            elif margin < 0:
                wins[j] += 1
            else:
                wins[i] += 0.5
                wins[j] += 0.5
    ranking = sorted(range(len(pool)),
                     key=lambda i: (-wins[i], len(pool[i][0])))
    return ranking, wins


def judge_audit(pool):
    """Winner must sweep the pool, beat both earlier rounds
    head-to-head, keep the flashlight hunt, and end on murder."""
    ranking, wins = pairwise(pool)
    winner, winner_scores = pool[ranking[0]]
    validate(winner)
    for token in ("1%", "filmed", "4K", "flashlight"):
        assert token in winner, f"winner lost its detail: {token}"
    assert winner.endswith("my own murder."), "punch must land last"
    assert wins[ranking[0]] == len(pool) - 1, "winner must sweep"
    for line, scores in pool[:2]:  # round one and round two lines
        margin = sum(w * (a - b) for w, a, b in
                     zip(WEIGHTS, winner_scores, scores))
        assert margin > 0, f"winner does not beat earlier round: {line}"
    return winner


def write_entry(line):
    """Write exactly the line (no trailing newline) and re-check."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == line
    return path


def main():
    for line, _ in POOL:
        validate(line)
    winner = judge_audit(POOL)
    write_entry(winner)
    print(f"{len(winner)}/{MAX_CHARS} chars: {winner}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
