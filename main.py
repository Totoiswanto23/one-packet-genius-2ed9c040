"""Write the single best upgrade for a packet of instant noodles.

The bounty asks for one English sentence of at most 180 characters
naming one real-world upgrade; the program validates the length,
single-line and one-sentence limits before writing ``entry.txt``
to ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
from pathlib import Path

MAX_CHARS = 180

ENTRY = (
    "Whisk one spoonful of peanut butter with hot noodle water and "
    "the seasoning into a glossy sauce, then toss the noodles until "
    "every strand wears that silky, spicy dan dan coat."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
