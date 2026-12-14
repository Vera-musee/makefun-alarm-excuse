#!/usr/bin/env python3
"""Alarm clock entry: nine snoozes, both calling in sick."""
import os
from pathlib import Path
LINE = "You hit snooze nine times, so I assumed we were both calling in sick."
assert 0 < len(LINE) <= 200 and "\n" not in LINE and LINE.endswith(".")  # alarm gate
out = Path(os.environ.get("OUTPUT_DIR", "/output")); out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
