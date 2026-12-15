from __future__ import annotations

import sys
from pathlib import Path

rapidpy_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(rapidpy_root))
# The simulated runs use the RAPID Main measurement worker when it is checked out.
if (rapidpy_root / "rapid_main" / "rapid_main").is_dir():
    sys.path.insert(0, str(rapidpy_root / "rapid_main"))

from manual_measurement_harness.app import main  # noqa: E402


if __name__ == "__main__":
    raise SystemExit(main())
