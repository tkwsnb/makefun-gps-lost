from pathlib import Path

RECALCULATION_NOTICE = "I have recalculated this route 47 times."
PASSENGER_CONFESSION = (
    "At this point I am not your navigator, I am your passenger, and I am also lost."
)
ENTRY = " ".join((RECALCULATION_NOTICE, PASSENGER_CONFESSION))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
