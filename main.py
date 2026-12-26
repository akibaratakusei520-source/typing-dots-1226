"""One line about watching typing dots disappear."""
from pathlib import Path

LINE = (
    "Those dots vanished, so I'm rehearsing replies to a message that "
    "may just be 'k' - while my tea goes cold for the third time."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
