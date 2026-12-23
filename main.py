"""Write the suitcase line to the output folder."""

import os
from pathlib import Path

# Final wording: nine days unopened, one damp souvenir of procrastination.
LINE = (
    "Day nine by the front door, still zipped around a damp swimsuit "
    "in a plastic bag you labeled 'tomorrow'."
)


def main() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
