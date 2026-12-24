"""Phone at 1%: the funniest excuse.

Writes one short excuse, in the phone's own voice, to
/output/entry.txt for the make.fun judge. The gate accepts
UTF-8 text of 1 to 140 characters that is not only whitespace.

The joke: the phone is dying at 1% because its owner spent
that last percent using it as a flashlight to hunt for the
charger -- while the phone itself was lying on top of it.
The excuse blames the owner, which is the twist: the phone
did not fail, it was sabotaged by the search for its cure.
"""

import os

ENTRY = (
    "Blame yourself: at 1% you used me as a flashlight "
    "to find my charger, and I was lying on it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the entry text, creating /output when needed."""
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError("entry must be 1-140 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
