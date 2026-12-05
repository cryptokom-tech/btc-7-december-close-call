from pathlib import Path

ENTRY = (
    "Bitcoin closes 7 December at $45,214 because a double low after three "
    "straight days above 125,000 BTC of capitulation volume sets up a retest "
    "that stalls just below the 45,500 breakdown close."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
    assert ENTRY.count("$") == 1, "entry must name exactly one price"
    assert ENTRY.endswith("."), "entry must be one complete sentence"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
