"""One-sentence review of a restaurant on the Moon.

The joke: the view is out of this world, the service is not —
literally, the waiter never showed up and neither did the oxygen.
Writes the review to /output/entry.txt for the make.fun bounty.

Five stars for the view, zero for the menu — the harshest honest
review a lunar diner could leave, in a single sentence.
"""

import os

REVIEW = (
    "The Moon earns five stars for the view and none for the menu: "
    "cold dust, crater seating, and Earthrise on the house, but the "
    "waiter never arrived and neither did the oxygen."
)

OUT_DIR = "/output"
OUT_FILE = os.path.join(OUT_DIR, "entry.txt")


def save_review(text: str) -> str:
    """Write the review to the output file and return it."""
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(text)
    return text


if __name__ == "__main__":
    print(save_review(REVIEW))
