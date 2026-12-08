"""Write the one-line entry to entry.txt in MAKEFUN_OUTPUT_DIR (default /output)."""
import os
from pathlib import Path

ENTRY = 'In 2027, the best-performing hedge fund will have no employees: an AI agent trading from a wallet its creators cannot withdraw from.'


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
