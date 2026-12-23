"""Write the entry after validating it."""

from pathlib import Path

SOURCE = Path(__file__).with_name("entry.txt")


def main() -> None:
    text = SOURCE.read_bytes()
    decoded = text.decode("utf-8")
    if len([line for line in decoded.splitlines() if line.strip()]) != 1:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(decoded) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    dst = Path("/output/entry.txt")
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(text)
    print(decoded)


if __name__ == "__main__":
    main()
