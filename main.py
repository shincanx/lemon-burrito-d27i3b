"""Lemon burrito fridge complaint for the make.fun one-line bounty.

Angle chosen after drafting six unrelated fridge grievances and
discarding the ones that overlapped earlier entries: no egg cartons,
no panic-cleaning for a parent, no phone left chilling inside.
The surviving image is auditory first and visual second. A fridge
hum is such a constant domestic sound that it starts to feel like
the appliance is withholding information, and the payoff reveals
that the great secret is almost nothing: one lemon half, carefully
foil-wrapped with far more ceremony than it deserves, sitting in
an otherwise empty cold box like a tiny burrito. The humour comes
from that mismatch between the dramatic hum and the pathetic
inventory, plus the very human habit of preserving a lemon half
as if it were a future meal rather than a garnish with ambitions.
The line stays a single sentence, well under the character cap,
and needs no setup beyond anyone who has opened a sparse fridge
late at night and found exactly one ingredient pretending to be
dinner.
"""

import os
from pathlib import Path

ENTRY = (
    "My fridge hums all night like it's keeping a secret, and the secret "
    "is a lemon half wrapped in foil like a tiny burrito, guarding "
    "absolutely nothing else edible."
)


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
