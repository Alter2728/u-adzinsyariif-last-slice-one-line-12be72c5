"""Write the Last Slice one-line entry text (1-140 chars) to /output."""

import os
from pathlib import Path

ENTRY = (
    "Nobody took me, so I took the whole box as my studio apartment. "
    "Rent's due at breakfast."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise SystemExit("entry text is outside the 1-140 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
