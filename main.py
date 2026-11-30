from pathlib import Path
import os

ROAST = 'Go bans the ternary operator for readability, then makes you format dates by reciting "Jan 2, 2006 at 3:04pm" like an alibi.'


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(f"{ROAST}\n", encoding="utf-8")
    os.chmod(output_file, 0o644)
    print(ROAST)


if __name__ == "__main__":
    main()
