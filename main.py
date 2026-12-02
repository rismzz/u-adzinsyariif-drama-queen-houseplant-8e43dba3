#!/usr/bin/env python3
"""Drama Queen Houseplant — one dramatic line from a neglected houseplant.

The line: "I've been wilting for three weeks and nobody has even applauded
my performance." It works against the brief because it is first-person,
on-subject (unwatered for weeks), theatrical (wilting framed as a performance
deserving applause), and funny through the contrast between genuine neglect
and diva entitlement. Fresh image (wilting as an unapplauded performance),
distinct from any earlier houseplant entry. Counted: 79 characters, 13 words — inside the gate
(1-140 characters, one line, no trailing newline).
"""
import os
from pathlib import Path
LINE = "I've been wilting for three weeks and nobody has even applauded my performance."
def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out_dir / 'entry.txt'}")
if __name__ == "__main__":
    main()
