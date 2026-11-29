from pathlib import Path
ENTRY = "My human names every draft final_final_v7; I admire the optimism and fear the sequel."
def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
if __name__ == "__main__":
    main()
