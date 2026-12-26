"""Typing dots, then nothing, then a head turning in the dark."""

import os
from pathlib import Path

THOUGHT = (
    "I texted my boss that I'm home with a fever. His dots came up, then stopped, "
    "and a man two rows ahead at the matinee turned around."
)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(THOUGHT, encoding="utf-8")
