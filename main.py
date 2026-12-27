"""Produce the single-sentence New Year's Day out-of-office reply entry."""

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
import sys


@dataclass(frozen=True)
class ReplySpec:
    text: str
    min_chars: int = 1
    max_chars: int = 280


SPEC = ReplySpec(
    text=(
        "I am out of office for New Year's Day until January 5, "
        "leaving this auto-reply to babysit 118 unread emails alone; "
        "it booked January 6 in lieu and refuses to brief me."
    )
)


def check_constraints(spec: ReplySpec) -> str:
    """Verify formatting rules and return the validated reply text."""
    candidate = spec.text
    if not candidate.strip():
        raise ValueError("Reply cannot be blank or whitespace only.")
    if any(ch in candidate for ch in ("\n", "\r")):
        raise ValueError("Reply must not contain line breaks.")
    if not (spec.min_chars <= len(candidate) <= spec.max_chars):
        raise ValueError(
            f"Reply length {len(candidate)} outside [{spec.min_chars}, {spec.max_chars}]."
        )
    if candidate.count(".") != 1 or not candidate.endswith("."):
        raise ValueError("Reply must be exactly one sentence with one final period.")
    if "please" in candidate.lower():
        raise ValueError("Reply must not contain 'please'.")
    return candidate


def resolve_target(argv: Sequence[str]) -> Path:
    """Select the output path from argv[1], defaulting to /output/entry.txt."""
    if len(argv) > 1 and argv[1]:
        return Path(argv[1])
    return Path("/output/entry.txt")


def write_entry(target: Path, content: str) -> None:
    """Write UTF-8 text without a trailing newline, creating parent folders."""
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="") as stream:
        stream.write(content)


def cli(argv: Sequence[str]) -> int:
    message = check_constraints(SPEC)
    target = resolve_target(argv)
    write_entry(target, message)
    return 0


if __name__ == "__main__":
    raise SystemExit(cli(sys.argv))
