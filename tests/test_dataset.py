"""Tests for src/data/dataset.py."""

from __future__ import annotations

import polars as pl
import torch


def _make_df(n: int = 10) -> pl.DataFrame:
    return pl.DataFrame(
        {
            "global_view": [[float(i)] * 201 for i in range(n)],
            "local_view": [[float(i)] * 61 for i in range(n)],
            "label": [i % 2 for i in range(n)],
        }
    )


def test_dataset_length() -> None:
    from toi_triage.data.dataset import KeplerTCEDataset
    ds = KeplerTCEDataset(_make_df(10))
    assert len(ds) == 10


def test_dataset_item_shapes() -> None:
    from toi_triage.data.dataset import KeplerTCEDataset
    ds = KeplerTCEDataset(_make_df(5))
    g, l, lbl = ds[0]
    assert g.shape == (201,)
    assert l.shape == (61,)
    assert lbl.shape == (1,)


def test_dataset_item_dtypes() -> None:
    from toi_triage.data.dataset import KeplerTCEDataset
    ds = KeplerTCEDataset(_make_df(5))
    g, l, lbl = ds[0]
    assert g.dtype == torch.float32
    assert l.dtype == torch.float32
    assert lbl.dtype == torch.float32


def test_dataset_label_values() -> None:
    from toi_triage.data.dataset import KeplerTCEDataset
    ds = KeplerTCEDataset(_make_df(10))
    labels = {ds[i][2].item() for i in range(len(ds))}
    assert labels <= {0.0, 1.0}


def test_dataset_view_values() -> None:
    from toi_triage.data.dataset import KeplerTCEDataset
    ds = KeplerTCEDataset(_make_df(3))
    g, _, _ = ds[2]
    assert torch.allclose(g, torch.full((201,), 2.0))
