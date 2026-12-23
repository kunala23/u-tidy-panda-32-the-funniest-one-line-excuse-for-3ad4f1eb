"""Funniest one-line excuse: late because the cat sat on my shoes.

Writes one line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output). The gate for this competition
is UTF-8 text of 1 to 159 characters, so the line plus its newline
must stay within that.
"""

import os
from pathlib import Path

# The comedy is the hostage negotiation: the cat is not merely on the
# shoes, it is awake, staring, and has made moving a moral decision.
LINE = (
    "Sorry I'm late - my cat fell asleep on both my warm shoes, one eye "
    "open, and moving her now would make me the villain of this meeting."
)


def main() -> None:
    assert 1 <= len(LINE) + 1 <= 159, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.iterdir():
        if old.is_file():
            old.unlink()
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
