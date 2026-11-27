import os
from pathlib import Path

ENTRY = """Outside this sentence, weather.
Inside, you stayed under the awning
until the rain learned to whisper.

Thank you for waiting
beside me, not ahead of me."""


def write_entry(output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    write_entry(output_dir())


if __name__ == "__main__":
    main()
