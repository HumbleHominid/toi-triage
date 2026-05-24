"""Tests for src/preprocess/views.py."""

from __future__ import annotations

import pytest

from toi_triage.preprocess import views


def test_phase_fold_raises_not_implemented(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    with pytest.raises(NotImplementedError):
        views.phase_fold(lc["time"], lc["flux"], lc["period"], lc["t0"])


def test_global_view_raises_not_implemented(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    with pytest.raises(NotImplementedError):
        views.global_view(lc["time"], lc["flux"], lc["period"], lc["t0"])


def test_local_view_raises_not_implemented(synthetic_light_curve) -> None:
    lc = synthetic_light_curve
    with pytest.raises(NotImplementedError):
        views.local_view(
            lc["time"], lc["flux"], lc["period"], lc["t0"], lc["duration"]
        )
