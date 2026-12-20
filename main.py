"""AI stocks or Bitcoin, one line, one year out (make.fun entry)."""
import os

CALL = "Bitcoin wins the next year"
REASON = "AI stocks must earn their multiples, while Bitcoin only has to survive its doubters"
CLOSER = "scarcity never misses earnings"
LINE = f"{CALL}: {REASON} — and {CLOSER}."
MAX_CHARS = 180  # gate: 1-180 characters


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
