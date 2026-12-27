import os

LINE = "Spread mayo on the outside of two thick sourdough slices, fill with 1/2 cup grated sharp cheddar and 1/4 cup gruy\u00e8re plus a pinch of mustard powder, cook covered on low 4 min a side until deep gold."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
