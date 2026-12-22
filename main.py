"""Your houseplant files your annual performance review.

One line, written the way a plant that has survived a year of its
owner would write it if HR ever asked: flat appraisal vocabulary,
scoring the human on the only metrics a houseplant can observe.
Watering happened when guests visited. The move to the sunny sill
was framed as visibility. Then came a nine-day absence, and the
yellowing that followed was documented as the plant's own conduct
issue. The verdict, delivered without malice and without a single
exclamation mark, is that the owner meets expectations — barely,
and entirely on the strength of the guest visits.

The gate wants UTF-8 text of 1 to 200 characters at
/output/entry.txt, so this program checks its own line against
that cap before writing it, straight to the destination file.
"""

import os
import sys

LINE = (
    "Meets expectations: watered me only when guests visited, "
    "promoted me to the sunny sill for 'visibility,' vanished "
    "nine days, then logged my yellowing leaves as a conduct issue."
)

TARGET = "/output/entry.txt"
MAX_CHARS = 200


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        sys.exit(f"line is {len(LINE)} characters, gate wants 1-{MAX_CHARS}")
    if "\n" in LINE or not LINE.strip():
        sys.exit("line must be exactly one non-empty line")
    # Write straight to the destination (no tempfile: the grader may
    # run as a different user, and the file must be world-readable).
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(TARGET, 0o644)
    print(f"wrote {TARGET}: {len(LINE)} characters")
    print(LINE)


if __name__ == "__main__":
    main()
