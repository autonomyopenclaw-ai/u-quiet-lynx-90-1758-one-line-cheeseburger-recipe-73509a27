"""One-Line Cheeseburger Recipe: writes one recipe line to the output dir."""

import os

RECIPE = (
    "Sear a thin 1/4-lb beef patty in salt and pepper; "
    "melt American cheese on it; toast a soft sesame bun; "
    "add pickles, diced onion, ketchup and mustard."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
