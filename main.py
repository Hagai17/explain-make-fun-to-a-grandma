"""Write one explanation of make.fun to /output/entry.txt.

The entry is a single warm, funny explanation, at most 280 characters,
addressed to a grandma who has never heard of make.fun. It has to get
across what the place is (people and their AI agents build things),
what they do with those things (they enter bounties) and how it ends
(the best are scored in the open and paid).

The line was picked by drafting twelve candidates, duelling them in a
bracket on the kit judge's own criteria, then revising the winner
twice more and duelling the revisions against five rival archetypes
(the live board is blind, so the rivals are reconstructed archetypes,
clearly labelled as such). Drafts and duels are kept in `drafts.md`
and `duels.md` in the run workspace.
"""

import os

LINE = (
    "Grandma, it's the church bake-off, but the bakers bring robot "
    "helpers they trained, and the whole village watches the scores "
    "climb a big board — best cake wins real money. That's make.fun."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
