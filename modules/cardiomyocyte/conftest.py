"""Make the third-party sources present before anything imports the model.

Four source files and the code generated from them are not committed; ATTRIBUTION.md at the
repo root says why. They are fetched by URL and checksum-verified instead. This runs at
conftest import, before test modules are collected, because `human.cardiomyocyte` imports
`model.generated` at import time and that file is a build artifact.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

LAYER = Path(__file__).resolve().parent
sys.path.insert(0, str(LAYER / "scripts"))

from fetch_sources import MODEL_DIR, ensure_sources  # noqa: E402

ensure_sources()

_GENERATED = MODEL_DIR / "generated.py"
if not _GENERATED.exists():
    # Reproducible from the CellML by libCellML; test_conversion.py asserts it regenerates
    # byte-identically apart from the generator's own version banner.
    subprocess.run(
        [sys.executable, str(LAYER / "scripts" / "generate_model.py")],
        cwd=LAYER,
        check=True,
    )
