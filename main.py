"""SOL Tomorrow: The Sharpest One-Line Call.

Builds one single-line price call for tomorrow's SOL close from named
components: a target price, the desk working the flow, the exact size of
the treasury deposit behind it, and the concrete market effect.

Standard library only. Offline only, no external processes, no file reads
outside this script. Output goes to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output).
"""

import os

# --- Components of the call -------------------------------------------------
TARGET_PRICE = "$61.20"
DESK = "FalconX"
TREASURY = "Forward Industries"
DEPOSIT_SIZE = "636,000-SOL"
CEILING = "$62"

def possessive(name: str) -> str:
    """Possessive form: names ending in 's' take just an apostrophe."""
    return name + "'" if name.endswith("s") else name + "'s"


# The call is assembled from its parts so each piece stays inspectable.
PARTS = [
    "SOL closes at",
    TARGET_PRICE,
    "tomorrow as",
    DESK,
    "works",
    possessive(TREASURY),
    DEPOSIT_SIZE,
    "deposit into bids,",
    "capping every rally above",
    CEILING + ".",
]


def build_call() -> str:
    """Assemble the one-line call from its named components."""
    return " ".join(PARTS)


def check_length(text: str) -> None:
    """Guard: a one-line call must fit the 1-160 character window."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} outside 1-160 characters")
    if "\n" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    call = build_call()
    check_length(call)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(call + "\n")

    print(call)
    print(f"chars={len(call)} bytes={len(call.encode('utf-8'))}")


if __name__ == "__main__":
    main()
