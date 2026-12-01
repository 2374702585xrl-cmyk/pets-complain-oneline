import os

LINE = "He calls me dramatic, yet he's the one who reheats fish at midnight and then blames the smell on me. — the cat"

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Entry for the make.fun bounty: Pets Complain: One Line, One Laugh (final)
