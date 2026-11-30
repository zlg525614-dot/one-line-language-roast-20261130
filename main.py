import os
from pathlib import Path

ROAST = (
    "TypeScript blocks your illegal type cast\u2014then its own compiler error "
    "leans in and whispers, \"Just launder it through 'unknown' first.\""
)

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(f"{ROAST}\n", encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    print(ROAST)


if __name__ == "__main__":
    main()
