"""The Funniest Thing Your Phone Would Say.

Entry for make.fun bounty
u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.

Writes the winning line to /output/entry.txt.
"""

import os

LINE = " ".join(
    [
        # Setup: the phone's battery, spent on the owner's habit.
        "My battery dies at 9 p.m. every night because you spent six hours "
        "watching a man restore a rusty axe.",
        # Witness: the phone stayed awake for all of it.
        "I stayed awake for all of it.",
        # Punch: the owner did not. The phone outlasted its human.
        "You fell asleep at the good part.",
    ]
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
