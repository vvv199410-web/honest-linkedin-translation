"""Honest LinkedIn Humblebrag Translation: write it to /output/entry.txt.

The translation: the "humbled to announce" post, minus the varnish —
the job came from an uncle's golf buddy after a failed interview loop,
so networking beat knowing things, again.
"""

import os

ENTRY = (
    "Humbled to announce I got the job my uncle's golf buddy created for me after I failed the interview loop, proving once again that networking beats knowing things."
)


def validate(text):
    """The gate: one sentence of at most 240 characters."""
    assert 1 <= len(text) <= 240, f"entry is {len(text)} characters"
    assert text.endswith(".") and text.count(".") == 1, "must be one sentence"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
