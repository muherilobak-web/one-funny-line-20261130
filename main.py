# One Funny Line — entry program.
# This program writes a single funny line to entry.txt in the output folder.

import os
import sys
from pathlib import Path

LINE = "I asked my smart speaker to tell me a joke, so it read my search history out loud."


def main() -> int:
    program_dir = Path(__file__).resolve().parent
    output_dir_value = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir_value:
        output_dir = Path(output_dir_value)
    else:
        output_dir = program_dir / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    # A one-line entry must stay a single line of 1-200 characters.
    if not 1 <= len(LINE) <= 200:
        print(f"error: funny line is {len(LINE)} characters, expected 1-200", file=sys.stderr)
        return 1
    target.write_text(LINE, encoding="utf-8")
    print(f"Wrote {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
