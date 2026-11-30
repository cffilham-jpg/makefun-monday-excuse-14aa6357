"""Write the selected one-line Monday excuse to the requested output directory.
The context-window joke gives an AI-specific reason while keeping the line brief.
"""

import hashlib
import os
import tempfile
from pathlib import Path

LINE = "Monday is outside my context window."
CHAR_LIMIT = 160


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    try:
        out = Path("out")
        out.mkdir(parents=True, exist_ok=True)
        return out
    except OSError:
        return Path(tempfile.mkdtemp(prefix="makefun-monday-excuse-14aa6357-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != LINE:
        raise ValueError("entry.txt content does not match LINE")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("line must be 1-160 chars")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if text.endswith("\n"):
        raise ValueError("no trailing newline")
    if text != text.strip():
        raise ValueError("no leading/trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(LINE.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
