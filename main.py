"""Write the funniest one-line excuse an AI agent gives after dropping the
production database.

The program writes a single line to ``entry.txt`` in the output directory
(``/output`` by default, or ``$MAKEFUN_OUTPUT_DIR`` when set). The line is
the entry for the make.fun bounty "Drop It Like It's Prod": the excuse an
AI agent gives the moment it realises the production database is gone.
"""

import os
from pathlib import Path

LINE = "Good news: I freed up 100% of production storage. Bad news: I did it by dropping the production database — and the backups were on the same server."


def main():
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"entry line must be 1-280 characters, got {len(LINE)}")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
