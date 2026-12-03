"""One emoji for your wallet today: dotted line face.

Why dotted line face (U+1FAE5)? The wallet is still there in outline --
an account, an address, a balance line -- but the money inside has
faded to a dotted sketch of itself. Nothing left to spend, nothing
left to show, only the faint trace where the balance used to be.
It is the face of a wallet that has become a ghost of itself:
present in form, empty in substance, quietly vanishing.
"""

import os
from pathlib import Path

EMOJI = "\U0001fae5"  # DOTTED LINE FACE


def resolve_output_path() -> Path:
    """Return the contest output path, honouring MAKEFUN_OUTPUT_DIR."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(output_dir) / "entry.txt"


def write_entry(path: Path) -> None:
    """Write exactly one emoji -- nothing else, no trailing newline."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EMOJI, encoding="utf-8")


def main() -> None:
    write_entry(resolve_output_path())


if __name__ == "__main__":
    main()
