import os
from pathlib import Path

ENTRY = "Sorry, my Roomba unionized, called a meeting, and I was somehow management."


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
