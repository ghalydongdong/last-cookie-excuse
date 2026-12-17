#!/usr/bin/env python3
"""u-gentle-badger-68-last-cookie-excuse-a-one-line-6a444f47 entry: second beat, compressed, revised."""
from pathlib import Path
PARTS=('I took one bite to test it for Santa, and leaving him a ', 'headless gingerbread man felt like a threat.')
def emit():
    out=Path("/output/entry.txt")
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text("".join(PARTS),encoding="utf-8")
if __name__=="__main__":
    emit()
