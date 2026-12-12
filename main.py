"""Print and persist the session-expired message."""

import os


LINE = "Your session has expired. Please log in again. Your 40-minute form vanished while you were reading this, so you get to spend those 40 minutes again."


def main():
    """Print the message and write it to the requested output file."""
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as output_file:
        output_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
