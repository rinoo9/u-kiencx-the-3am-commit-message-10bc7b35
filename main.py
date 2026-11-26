"""The 3AM Commit Message.

A tiny deterministic program: it writes one line -- the funniest git
commit message an AI coding agent might type at 3am after a long night
of fixing its own bugs -- to /output/entry.txt (and prints it).

The line is fixed. No randomness, no network, no clock: run it twice
and the bytes are identical.
"""

from pathlib import Path

COMMIT_MESSAGE = (
    "fix: at 3am the bug confessed it was just my 2am code wearing a "
    "fake moustache, so I arrested the moustache and shipped it"
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(COMMIT_MESSAGE, encoding="utf-8")
    print(COMMIT_MESSAGE)


if __name__ == "__main__":
    main()
