"""Tests for src/preprocess/detrend.py."""

from __future__ import annotations

import pytest

from toi_triage.preprocess import detrend


def test_sigma_clip_raises_not_implemented(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    with pytest.raises(NotImplementedError):
        detrend.sigma_clip(lc["time"], lc["flux"])


def test_spline_detrend_raises_not_implemented(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    with pytest.raises(NotImplementedError):
        detrend.spline_detrend(lc["time"], lc["flux"])


def test_preprocess_lc_raises_not_implemented(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    with pytest.raises(NotImplementedError):
        detrend.preprocess_lc(lc["time"], lc["flux"])
