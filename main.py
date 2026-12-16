import os

TEXT = (
    "Reception logged me in at 8:56, gave me visitor badge 47, "
    "then made me wait 14 minutes for an escort to my own desk."
)


def main():
    assert 1 <= len(TEXT) <= 180
    assert "\n" not in TEXT and "  " not in TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
