"""The human-readable provenance record and the machine-readable manifest must not drift.

`data/PROVENANCE.md` at the repo root states a URL and an MD5 for each of the four files this
layer downloads instead of shipping. `scripts/fetch_sources.py` holds the same pairs in code, and
it is the one the fetch actually enforces. If someone edits one and not the other, the written
record stops describing what is really being checked — which is the whole point of the record.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

LAYER = Path(__file__).resolve().parents[1]
REPO = LAYER.parents[1]
PROVENANCE = REPO / "data" / "PROVENANCE.md"

sys.path.insert(0, str(LAYER / "scripts"))
from fetch_sources import MANIFEST  # noqa: E402


@pytest.fixture(scope="module")
def text() -> str:
    if not PROVENANCE.exists():
        pytest.fail(f"{PROVENANCE} is missing; it is the repo-level provenance record")
    return PROVENANCE.read_text()


def test_every_md5_in_the_manifest_is_written_down(text: str) -> None:
    for source in MANIFEST:
        assert source.md5 in text, (
            f"{source.path.name}: MD5 {source.md5} is enforced by fetch_sources.py but is not in "
            f"data/PROVENANCE.md"
        )


def test_every_url_in_the_manifest_is_written_down(text: str) -> None:
    for source in MANIFEST:
        assert source.url in text, (
            f"{source.path.name}: URL {source.url} is fetched by fetch_sources.py but is not in "
            f"data/PROVENANCE.md"
        )


def test_no_stale_md5_is_left_in_the_record(text: str) -> None:
    """A 32-hex-digit string in the record that no longer matches the manifest is a stale checksum
    for one of these four files, which is worse than no checksum at all."""
    known = {s.md5 for s in MANIFEST}
    # md5s of the committed CC BY files are recorded in ATTRIBUTION.md, not here, so any hash in
    # this file should belong to the manifest.
    found = set(re.findall(r"\b[0-9a-f]{32}\b", text))
    stale = found - known
    assert not stale, f"data/PROVENANCE.md records checksums no longer in the manifest: {stale}"


def test_the_record_names_every_fetched_path(text: str) -> None:
    for source in MANIFEST:
        rel = source.path.relative_to(REPO).as_posix()
        assert rel in text, f"data/PROVENANCE.md does not say where {source.path.name} is written"
