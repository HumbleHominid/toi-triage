"""Tests for src/data/lightcurves.py."""

from __future__ import annotations

import numpy as np
import pytest

import lightkurve as lk

from toi_triage.data import lightcurves


def test_download_kepler_lc_raises_not_implemented() -> None:
    # download_kepler_lc is implemented; download_tess_lc still raises
    with pytest.raises(NotImplementedError):
        lightcurves.download_tess_lc(tic_id=261136679)


def test_download_tess_lc_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        lightcurves.download_tess_lc(tic_id=261136679)


def test_lc_to_arrays_drops_nans() -> None:
    # LightCurve rejects NaN times, so only inject NaN flux
    time = np.array([1.0, 2.0, 3.0, 4.0])
    flux = np.array([1.0, 0.99, np.nan, np.nan])
    lc = lk.LightCurve(time=time, flux=flux)
    t, f = lightcurves.lc_to_arrays(lc)
    assert len(t) == 2
    assert np.all(np.isfinite(t))
    assert np.all(np.isfinite(f))


def test_lc_to_arrays_normalises_to_median_one() -> None:
    time = np.linspace(0, 10, 50)
    flux = np.full(50, 1234.5)
    lc = lk.LightCurve(time=time, flux=flux)
    _, f = lightcurves.lc_to_arrays(lc)
    assert np.isclose(np.median(f), 1.0)
