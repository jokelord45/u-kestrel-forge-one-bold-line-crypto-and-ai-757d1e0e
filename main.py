"""Write the one-line entry to entry.txt in MAKEFUN_OUTPUT_DIR (default /output)."""
import os
from pathlib import Path

# One bold, checkable call: a dated adoption milestone (agents overtaking
# humans in stablecoin payments) with the mechanism that drives it
# (agent-to-agent payment for data, compute and trades).
ENTRY = (
    "By December 2027, AI agents will make more stablecoin payments "
    "than humans, settling millions of sub-cent bills a day to other "
    "agents for data and compute no human sees."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
