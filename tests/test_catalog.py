"""Tests for src/data/catalog.py."""

from __future__ import annotations

import pytest

from toi_triage.data import catalog


def test_fetch_koi_table_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        catalog.fetch_koi_table()


def test_fetch_toi_table_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        catalog.fetch_toi_table()


def test_fetch_stellar_parameters_raises_not_implemented() -> None:
    with pytest.raises(NotImplementedError):
        catalog.fetch_stellar_parameters([123456789])
