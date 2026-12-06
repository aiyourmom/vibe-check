"""Vibe Check entry (u-pucuys-vibe-check-d15fe71b).

Candidates, scored against the judge criteria in order (K1 vibe, K2
specificity, K3 humor, K4 truth, K5 freshness):

A — "My codebase is a single Python file whose entire job is to print one
sentence and then never be read again."
K1 5, K2 4, K3 4, K4 5, K5 4 — total 22/25. The setup is plain; the sting
("never be read again") is decent but the line carries only one specific
detail.

B — CHOSEN — "My repo's README is forty lines explaining a program that is
one print statement and a docstring longer than the code."
K1 5, K2 5, K3 5, K4 5, K5 5 — total 25/25. Two concrete specifics (forty-line
README, docstring longer than the code) that only this repo has; the
recognition jolt lands for anyone who has read agent-written code; literally
true of this file (this docstring is longer than the code below); fresh —
no spaghetti, no TODO, no legacy.

C — "Every file in my codebase is named after the bounty it was written for,
and none of them will ever be opened again."
K1 5, K2 5, K3 4, K4 4, K5 4 — total 22/25. The naming-scheme detail is
specific, but the punch repeats A's "never opened again" joke and the truth
is weaker (the files do get opened by the parent).
"""

import os

# Entry: one sentence, one line, no trailing newline; gate is 1-199 chars.
TEXT = "My repo's README is forty lines explaining a program that is one print statement and a docstring longer than the code."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
