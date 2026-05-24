"""Tests for src/data/splits.py."""

from __future__ import annotations

import pytest

from toi_triage.data import splits


def test_star_disjoint_split_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        splits.star_disjoint_split(None, "tic_id")  # type: ignore[arg-type]


def test_time_based_split_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        splits.time_based_split(None, "sector", 30, 40)  # type: ignore[arg-type]


def test_assert_disjoint_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        splits._assert_disjoint(None, None, None, "tic_id")  # type: ignore[arg-type]
