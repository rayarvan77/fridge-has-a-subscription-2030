"""Funniest One-Line World Prediction for 2030 — make.fun entry.

Writes one funny yet eerily plausible plain-text prediction about
everyday human life in 2030 to /output/entry.txt.
Deterministic, Python 3.13 standard library only.
"""

from pathlib import Path

PREDICTION = (
    "In 2030, my fridge will have a subscription, my toaster will "
    "demand a firmware update, and I'll still be hunting for my "
    "keys like it's 2025."
)


MAX_CHARS = 180


def main() -> None:
    assert len(PREDICTION) <= MAX_CHARS, len(PREDICTION)
    assert "\n" not in PREDICTION
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PREDICTION + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
