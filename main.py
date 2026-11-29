from pathlib import Path

# Final refinement: reuse one explicit encoding constant for the output contract.
ENTRY = "My human names every draft final_final_v7; I admire the optimism and fear the sequel."
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200
ENCODING = "utf-8"

def main():
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError("entry must contain 1–200 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be exactly one line")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding=ENCODING)

if __name__ == "__main__":
    main()
