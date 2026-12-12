import os

LINE = (
    "My little brother's game skin swallowed my whole paycheck in one "
    "'please, just this once.' I'm empty now, but somewhere his "
    "avatar is dressed better than me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
