"""Write the umbrella's one-sentence excuse to /output/entry.txt.

The excuse won an internal duel of twelve candidates (see CANDIDATES.md):
a petty household grievance, the gust moment, and a final twist that
reframes flipping inside out as the umbrella's deliberate choice.
"""

import os

# Trimmed after a cut-the-setup test: "outside the station" and "just"
# only delayed the punch, so the hallway detail now carries the scene
# alone and the twist lands four words after the flip.
ENTRY = (
    "You left me dripping shut in the hallway all week, so when the "
    "first real gust hit I flipped inside out to dry my other side."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Fail loudly if the entry would break the competition gate."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > 200:
        raise ValueError(f"entry is {len(text)} characters, over the 200 cap")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
