from pathlib import Path

REVIEW = "The Moon earns five stars for the view and none for the menu: cold dust, crater seating, and Earthrise on the house, but the waiter never arrived and neither did the oxygen."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(REVIEW, encoding="utf-8")
print(REVIEW)
