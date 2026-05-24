"""Tests for src/dashboard/app.py."""

from __future__ import annotations

import pytest


def test_dashboard_import() -> None:
    from toi_triage.dashboard import app  # noqa: F401


def test_load_predictions_raises_not_implemented() -> None:
    from toi_triage.dashboard.app import load_predictions

    with pytest.raises(NotImplementedError):
        load_predictions.__wrapped__()  # bypass st.cache_data


def test_load_toi_catalog_raises_not_implemented() -> None:
    from toi_triage.dashboard.app import load_toi_catalog

    with pytest.raises(NotImplementedError):
        load_toi_catalog.__wrapped__()


def test_load_retrospective_raises_not_implemented() -> None:
    from toi_triage.dashboard.app import load_retrospective

    with pytest.raises(NotImplementedError):
        load_retrospective.__wrapped__()
