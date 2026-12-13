import os

LINE = (
    "Grandma's tomato-egg stir-fry: salt the chopped tomatoes and let them "
    "weep into the hot pan first, so the eggs scramble in tomato juice, not "
    "oil - sweet, jammy, gone before the rice even lands."
)
assert 1 <= len(LINE) <= 200


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
