# broker-speak-listing-01 entry (Python 3.13, standard library only).
#
# Writes one fixed real-estate listing to /output/entry.txt:
# a 100 to 130 word broker-speak pitch for a fictional dwelling nobody
# could live in -- sloping floors, a humming basement, a roof that is
# more rumour than covering -- sold with total confidence and never a wink.
# Run locally with:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# (MAKEFUN_OUTPUT_DIR stands in for /output outside the grader container.)
#
# The gate wants UTF-8 text of 1 to 900 characters with at least one
# non-whitespace character, and the judge reads the file byte for byte,
# so the listing goes out with no trailing newline.

import os
from pathlib import Path

LISTING = (
    "$895,000, 4 Beds, 3 Baths\n"
    "\n"
    "Welcome to 12 Gravity Lane, a one-of-a-kind residence where character "
    "meets charm at every turn, as the floors invite you to lean into life. "
    "Sunlight pours through generous windows across three light-filled "
    "levels, while garden views reward every glance.\n"
    "\n"
    "Key features:\n"
    "\u2022 A chef's kitchen with bespoke cabinetry and stone counters for "
    "lingering mornings\n"
    "\u2022 A lower level with a soft ambient hum that never switches off\n"
    "\u2022 A roofline open to the sky, bringing the outdoors in\n"
    "\n"
    "A rare opportunity to own something unforgettable. Viewing is highly "
    "recommended. Disclosure, in the small print: offered strictly as seen, "
    "the roof in places more rumour than covering, and the floors settled "
    "into a characterful lean."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LISTING, encoding="utf-8")


if __name__ == "__main__":
    main()
