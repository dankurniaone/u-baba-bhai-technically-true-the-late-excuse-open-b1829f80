import os

TEXT = (
    "Sorry I'm late. I took the shortcut I bragged about on Friday. "
    "It is shorter. It ends at a fence I now know personally."
)


def main():
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
