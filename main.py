"""Generate the final New Year's Day out-of-office reply entry."""

from io import open as io_open
from pathlib import Path
import sys


MESSAGE = (
    "I am out of office for New Year's Day until January 5, "
    "while this auto-reply supervises 114 unread emails; "
    "they reached a quorum and downgraded your deadline to a suggestion."
)


class EntryWriter:
    """Validate and persist a single-sentence UTF-8 competition entry."""

    DEFAULT_PATH = Path("/output/entry.txt")

    def __init__(self, text: str, max_length: int = 280) -> None:
        self.text = text
        self.max_length = max_length

    def validate(self) -> None:
        if not self.text or not self.text.strip():
            raise ValueError("Entry cannot be empty or whitespace only.")
        if "\n" in self.text or "\r" in self.text:
            raise ValueError("Entry must not contain newline characters.")
        if not (1 <= len(self.text) <= self.max_length):
            raise ValueError(
                f"Entry length {len(self.text)} must be between 1 and {self.max_length}."
            )
        if self.text.count(".") != 1 or not self.text.endswith("."):
            raise ValueError("Entry must be exactly one sentence with one final period.")
        if "please" in self.text.lower():
            raise ValueError("Entry must not contain the word 'please'.")

    def write(self, destination: Path | None = None) -> Path:
        self.validate()
        target = destination if destination is not None else self.DEFAULT_PATH
        target.parent.mkdir(parents=True, exist_ok=True)
        with io_open(target, mode="w", encoding="utf-8", newline="") as handle:
            handle.write(self.text)
        return target


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 and argv[1].strip() else None
    EntryWriter(MESSAGE).write(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
