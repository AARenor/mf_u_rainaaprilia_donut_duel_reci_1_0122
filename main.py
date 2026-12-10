"""Write one short donut-duel entry for make.fun."""

import os
import sys
from pathlib import Path

TEXT = (
    "By morning the dough has left a flour ring on the towel. "
    "250 g flour, 25 g sugar, 7 g yeast, 120 ml cold milk, 50 g butter, 1 egg; "
    "knead 8 min, fridge overnight. Cut, prove 30 min, fry 175°C 2 min a side. "
    "Glaze: 150 g icing sugar, 30 ml milk; set 15 min. The towel keeps the ring."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "entry must be 1 to 280 characters"
    output_dir_name = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir_name is None:
        output_dir_name = os.environ.get("OUTPUT_DIR")
    if output_dir_name is None:
        output_dir_name = "/output"
    output_dir = Path(output_dir_name)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
