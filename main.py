import argparse
import os
import sys

LINE = "Spread mayo on the outside of two thick sourdough slices, fill with 1/2 cup grated sharp cheddar and 1/4 cup gruy\u00e8re plus a pinch of mustard powder, cook covered on low 4 min a side until deep gold."


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the one-line grilled cheese recipe.")
    parser.add_argument("--output-dir", help="Directory to write entry.txt into (overrides MAKEFUN_OUTPUT_DIR).")
    args = parser.parse_args(argv)
    output_dir = args.output_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        write_entry(output_dir)
    except OSError as exc:
        print(f"error: could not write entry.txt to {output_dir!r}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
