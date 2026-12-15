import os

ENTRY = (
    "It's 2:47 a.m.: hold my frayed neck at exactly 42 degrees, don't "
    "breathe on this loose plug, and stop waking the screen to check — "
    "every time you look for 2%, you spend the 1%."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
