import os
from pathlib import Path

PARTS = [
    "Take the left ",
    "in 200 metres. ",
    "Your indicator ",
    "has blinked ",
    "since Tuesday; ",
    "I am treating it ",
    "as a cry for help, ",
    "not a plan.",
]


def entry_text() -> str:
    return "".join(PARTS) + "\n"


def output_path() -> Path:
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def main() -> None:
    text = entry_text()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(text, end="")


if __name__ == "__main__":
    main()
