"""The One Reply That Ends Any Group-Chat Argument — one message to /output/entry.txt."""
import os

ENTRY = (
    "New rule: whoever types the next paragraph has to read this whole "
    "thread aloud at Sunday dinner, in everyone's voices."
)
MAX_CHARS = 280
MAX_WORDS = 25
# The threat works because it is social, not logical: nobody wants to
# perform their own rant, in everyone's voices, in front of family.


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert len(ENTRY.split()) <= MAX_WORDS, len(ENTRY.split())
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
