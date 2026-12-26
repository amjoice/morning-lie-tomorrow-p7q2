"""Write the morning-lie sentence to entry.txt in the output directory."""

import os

SENTENCE = (
    "Tomorrow I'll wake up as someone who packed last night, laid out clean "
    "clothes, and went to bed on time, I promise myself while eating toast "
    "over the sink in yesterday's shirt, hunting for the keys I swore I'd "
    "left by the door."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
