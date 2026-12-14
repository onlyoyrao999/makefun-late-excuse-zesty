"""The Funniest One-Line Late Excuse."""

import os

TEXT = "Sorry I'm late — I left on time, but my reflection in the elevator looked so unprepared I had to go back upstairs and coach him through it."

def write_entry(text):
    """Write the entry to /output/entry.txt, falling back to ./entry.txt."""
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")


def main():
    write_entry(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
