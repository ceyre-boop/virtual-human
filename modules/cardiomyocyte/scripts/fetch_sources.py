#!/usr/bin/env python3
"""Fetch the third-party source files this layer reads, and verify their checksums.

These four files are not committed. Two of them, the O'Hara-Rudy CellML exposures, state
"The terms of use/license for this work is unspecified" on their own repository pages; the
other two come from a GPL-3.0 repository. Rather than redistribute either set, this repo
records the URL and the MD5 of exactly what was fetched on 2026-12-10 and downloads them on
demand. See ATTRIBUTION.md at the repo root, and PROVENANCE.md in this layer.

The checksums are the point: a file whose MD5 does not match the recorded one is deleted and
raises, because a silently changed upstream file would invalidate every gate scored against
it. Nothing here falls back to an unverified copy.

    uv run python scripts/fetch_sources.py          # fetch whatever is missing
    uv run python scripts/fetch_sources.py --check  # report, fetch nothing

`conftest.py` calls ensure_sources() once per test session, so the tests need no new step.
"""

from __future__ import annotations

import argparse
import hashlib
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

LAYER = Path(__file__).resolve().parents[1]
MODEL_DIR = LAYER / "src" / "human" / "cardiomyocyte" / "model"
CIPA_DIR = LAYER / "data" / "cipa"

_CIPA_COMMIT = "539ff80d6616895de5d943e7bfb77b346d195db4"
_CIPA_RAW = f"https://raw.githubusercontent.com/FDA/CiPA/{_CIPA_COMMIT}"


@dataclass(frozen=True)
class Source:
    """One file to fetch: where it goes, where it came from, and what it must hash to."""

    path: Path
    url: str
    md5: str
    note: str


MANIFEST: tuple[Source, ...] = (
    Source(
        path=MODEL_DIR / "ohara_rudy_2011.cellml",
        url="https://models.physiomeproject.org/e/71/Ohara_Rudy_2011.cellml",
        md5="dd2a89e71b0834c76a7de3bd2b767af7",
        note="O'Hara-Rudy 2011, Physiome exposure e/71; licence stated as unspecified",
    ),
    Source(
        path=MODEL_DIR / "ohara_rudy_2011_exposure639.cellml",
        url="https://models.physiomeproject.org/e/639/Ohara_Rudy_2011.cellml",
        md5="387b98a85500b55d27e1edc6b62520e4",
        note="the same model, exposure e/639; licence stated as unspecified",
    ),
    Source(
        path=CIPA_DIR / "Li2017_IC50.csv",
        url=f"{_CIPA_RAW}/Hill_fitting/data/Li2017_IC50.csv",
        md5="e30ee9cd0486dac33a5647375f7196be",
        note="FDA CiPA, GPL-3.0; IC50 (nM) and Hill coefficient per drug per current",
    ),
    Source(
        path=CIPA_DIR / "CiPA_training_drugs.csv",
        url=f"{_CIPA_RAW}/AP_simulation/data/CiPA_training_drugs.csv",
        md5="df335651a0f78041c8c782c672a4712f",
        note="FDA CiPA, GPL-3.0; free therapeutic plasma Cmax (nM) and torsade risk category",
    ),
)


class SourceError(RuntimeError):
    """A source file is missing and could not be fetched, or did not match its checksum."""


def md5_of(path: Path) -> str:
    return hashlib.md5(path.read_bytes()).hexdigest()


def _fetch(source: Source) -> None:
    source.path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with urllib.request.urlopen(source.url, timeout=120) as response:
            body = response.read()
    except (urllib.error.URLError, TimeoutError) as exc:
        raise SourceError(
            f"could not fetch {source.path.name} from {source.url}: {exc}\n"
            "This layer does not ship these files; see ATTRIBUTION.md for why. With no network, "
            "fetch them by hand to the paths in scripts/fetch_sources.py and check the MD5s."
        ) from exc

    got = hashlib.md5(body).hexdigest()
    if got != source.md5:
        raise SourceError(
            f"{source.path.name} fetched from {source.url} has MD5 {got}, but the gates were "
            f"scored against {source.md5}. Upstream changed, or the download is damaged. "
            "Nothing is written: a different file would invalidate every gate scored against it."
        )
    source.path.write_bytes(body)


def ensure_sources(verbose: bool = False) -> list[Source]:
    """Make every file in MANIFEST present and correct. Returns the ones fetched."""
    fetched: list[Source] = []
    for source in MANIFEST:
        if source.path.exists():
            got = md5_of(source.path)
            if got == source.md5:
                continue
            # A local copy that no longer matches is worse than none: remove and refetch.
            if verbose:
                print(f"  {source.path.name}: MD5 {got} != recorded, refetching")
            source.path.unlink()
        if verbose:
            print(f"  {source.path.name}: fetching from {source.url}")
        _fetch(source)
        fetched.append(source)
    return fetched


def check_sources() -> int:
    bad = 0
    for source in MANIFEST:
        rel = source.path.relative_to(LAYER)
        if not source.path.exists():
            print(f"MISSING  {rel}")
            bad += 1
        elif md5_of(source.path) != source.md5:
            print(f"CHANGED  {rel}  (MD5 {md5_of(source.path)}, recorded {source.md5})")
            bad += 1
        else:
            print(f"ok       {rel}")
    return bad


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="report what is present; fetch nothing"
    )
    args = parser.parse_args()

    if args.check:
        return 1 if check_sources() else 0

    try:
        fetched = ensure_sources(verbose=True)
    except SourceError as exc:
        print(f"\n{exc}", file=sys.stderr)
        return 1
    if fetched:
        print(f"{len(fetched)} file(s) fetched and checksum-verified.")
    else:
        print("All source files already present and matching their recorded MD5s.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
