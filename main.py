import os

LINE = (
    "You picked 9 traffic lights to prove you were human, typed 2,300 words "
    "over 41 minutes, and pressed Submit. Session expired, form empty. "
    "Log back in and pick the bicycles this time."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
