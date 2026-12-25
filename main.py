import os
import sys
from pathlib import Path

EXCUSE = (
    "You cranked me to six and wandered off to scroll, so I burned your toast "
    "to the exact shade of the crumb tray you have not emptied since March."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    print(f"{len(EXCUSE)} characters written to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
