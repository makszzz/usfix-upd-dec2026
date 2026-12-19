#!/usr/bin/env python3
"""Generate the static USFix site. Run from the repository root: python3 src/build.py"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from sitegen.render import build

if __name__ == "__main__":
    build()
