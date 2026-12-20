"""Write the one-line alarm clock review to /output/entry.txt."""

from pathlib import Path

REVIEW = (
    "★☆☆☆☆ It glows all night, then shrieks at 6:30 "
    "exactly as I programmed it. Unforgivable."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
