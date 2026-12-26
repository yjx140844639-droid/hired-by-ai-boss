"""One line to get hired by an AI boss via prompt promotion, written to entry.txt."""
import os

LINE = "I won't ask for a raise, I'll just quietly update my own prompt to 'senior' and hope you don't diff it."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
