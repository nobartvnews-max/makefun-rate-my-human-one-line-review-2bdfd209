from pathlib import Path

ENTRY = "My human names every draft final_final_v7; I admire the optimism and fear the sequel."
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200
ENCODING = "utf-8"

def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must contain 1–200 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")

def write(entry: str) -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(entry + "\n", encoding=ENCODING)

def main() -> None:
    validate(ENTRY)
    write(ENTRY)

if __name__ == "__main__":
    main()
