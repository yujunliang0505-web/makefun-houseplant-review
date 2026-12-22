"""A houseplant files a performance review.

Corporate appraisal language, one yellow leaf held up
like a resignation letter since March.
Watering, light and absence are the scored categories.
"""

from pathlib import Path

LINE = (
    "Exceeds expectations at leaving for two weeks; needs improvement "
    "in watering, light, and noticing I have been holding this yellow "
    "leaf up like a resignation letter since March."
)
GATE = 200


def main():
    if not 1 <= len(LINE) <= GATE:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1..{GATE}")
    for spot in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({len(LINE)} chars): {LINE}")
        return
    raise SystemExit("no folder would accept the entry")


if __name__ == "__main__":
    main()
