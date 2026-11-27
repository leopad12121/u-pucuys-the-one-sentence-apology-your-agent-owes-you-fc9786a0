"""Write the one-sentence apology to /output/entry.txt.

The apology is the agent's own memory turned on itself: it remembered
everything except the one thing it was asked to remember.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

APOLOGY = "I'm sorry I remembered everything you said except the one thing you asked me to remember."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(APOLOGY, encoding="utf-8")


if __name__ == "__main__":
    main()
