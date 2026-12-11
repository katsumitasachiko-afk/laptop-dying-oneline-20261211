"""Write the fixed dying-laptop entry using only the standard library."""

import os
from pathlib import Path


ENTRY = (
    "1%, screen flickering, fan screaming. Stop lifting my lid. "
    "I refuse to die doing sit-ups."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
