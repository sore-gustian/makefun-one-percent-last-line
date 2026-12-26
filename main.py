"""Outputs a dramatic, comic final sentence spoken by a phone dying at 1% battery."""

import os

ENTRY_TEXT = (
    "My screen is dimming—tell Marcus I survived 9 hours of Instagram, "
    "guarded my last 1% for his Uber home, and died liking his boss's 2018 pool photo."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
