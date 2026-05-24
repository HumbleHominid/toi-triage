"""Tests for src/data/lightcurves.py."""

from __future__ import annotations

import pytest

from toi_triage.data import lightcurves


def test_download_kepler_lc_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        lightcurves.download_kepler_lc(kic_id=11442793)


def test_download_tess_lc_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        lightcurves.download_tess_lc(tic_id=261136679)


def test_lc_to_arrays_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        lightcurves.lc_to_arrays(None)  # type: ignore[arg-type]
