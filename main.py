"""Lock every photographic slot, then swap in any small product.

The reusable formula and its filled mug example live in entry.txt.
This program prints them as committed and copies the identical bytes
into MAKEFUN_OUTPUT_DIR when the grader provides that folder.
"""

import os
import sys
from pathlib import Path

# Gate: 780 characters; the brief also asks for under 120 words.
FORMULA_CHAR_CAP = 780
FORMULA_WORD_CAP = 119
FORMULA_FILE = "entry.txt"


def formula_bytes() -> bytes:
    """Load the formula text stored beside this script."""
    formula_home = Path(__file__).resolve().parent
    return (formula_home / FORMULA_FILE).read_bytes()


def formula_checked(raw_bytes: bytes) -> str:
    """Confirm the formula fits both the character and word caps."""
    formula = raw_bytes.decode("utf-8")
    if formula.strip() == "":
        raise ValueError("product formula file is empty")
    if len(formula) > FORMULA_CHAR_CAP:
        raise ValueError(f"formula runs {len(formula)} chars")
    if len(formula.split()) > FORMULA_WORD_CAP:
        raise ValueError("formula uses 120 words or more")
    return formula


def formula_deliver(raw_bytes: bytes) -> None:
    """Place an exact copy in the grader folder when one is named."""
    studio_output = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if studio_output:
        print_landing = Path(studio_output) / FORMULA_FILE
        print_landing.parent.mkdir(parents=True, exist_ok=True)
        print_landing.write_bytes(raw_bytes)


def formula_main() -> int:
    """Validate the formula, deliver it, and show it to the seller."""
    payload = formula_bytes()
    formula = formula_checked(payload)
    formula_deliver(payload)
    # One display newline; sellers copy the formula, not the newline.
    sys.stdout.write(formula.rstrip("\n") + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(formula_main())
