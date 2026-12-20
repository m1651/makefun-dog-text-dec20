"""Write one dog text message to /output/entry.txt."""

import os

TEXT = (
    "Good news: I buried your car keys in the good dirt. "
    "Bad news: all the dirt looks good now. "
    "Great news: we walk everywhere, like I planned."
)


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


def main():
    try:
        write_entry("/output")
    except OSError:
        # Local runs may not be able to write to /output.
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        write_entry(local_dir)


if __name__ == "__main__":
    main()
