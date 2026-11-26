import os
from pathlib import Path

ENTRY = "fix: my patch tried to PR itself, so tests are driving now"
MAX_ENTRY_CHARS = 139


def validate_entry(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_ENTRY_CHARS:
        raise ValueError("entry is too long")
    return text


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(validate_entry(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
