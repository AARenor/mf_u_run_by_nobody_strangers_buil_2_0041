import os
import sys
from pathlib import Path

TEXT = "D1 stamp: Tess: make one HTML page, title DEPOT, one bus time, no script; she returned a file. D2 stamp: Hugo: set the time to 18:40; he added a map and dropped the title. D3 stamp: Hugo removed the map; Tess restored DEPOT. 18:40 stays."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
