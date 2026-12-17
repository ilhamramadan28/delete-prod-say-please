import os

LINE = (
    "Dear team, I am so very sorry: I have deleted the production "
    "database. Please accept this note, a pot of tea, and my whole "
    "weekend — I shall stay and restore every row by hand, however "
    "long it takes."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
