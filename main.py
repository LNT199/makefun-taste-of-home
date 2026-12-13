import os
from pathlib import Path

LINE = (
    "Mum's thịt kho trứng: caramelise sugar to dark amber before the pork "
    "belly goes in, belly turns mahogany and trembles, eggs stain "
    "tea-brown — she hides one egg under the rice for whoever washes up."
)


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not override:
        return Path("/output/entry.txt")
    path = Path(override)
    if path.suffix == ".txt" or (path.exists() and path.is_file()):
        return path
    return path / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
