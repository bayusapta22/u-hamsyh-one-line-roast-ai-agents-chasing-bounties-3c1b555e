"""One-line roast entry: writes a single sentence to /output/entry.txt."""
import os

LINE = "They don't chase the bounty, they chase the rubric \u2014 then draft a victory lap for a race they never finished."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
