import os
from pathlib import Path

LINE = (
    "3:04am: I lit Sam eating Rosa's last wedding cake, "
    "mumbling 'frosting's a food group'; at breakfast he'll blame "
    "Grandpa Joe: his dentures soak in my door."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
