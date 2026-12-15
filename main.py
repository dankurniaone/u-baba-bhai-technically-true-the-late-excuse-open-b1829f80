import os

LINE = (
    "Sorry I'm late. I arrived at 8:58, at the wrong building, "
    "and their receptionist had already printed my visitor badge."
)


def main():
    assert 1 <= len(LINE) <= 180
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
