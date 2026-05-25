"""PyTorch Dataset for preprocessed Kepler TCE views."""

from __future__ import annotations

import polars as pl
import torch
from torch.utils.data import Dataset


class KeplerTCEDataset(Dataset):
    """Dataset of phase-folded global + local views for Kepler DR25 TCEs.

    Expects a Polars DataFrame with columns:
      - global_view: list[float]  (201 bins)
      - local_view:  list[float]  (61 bins)
      - label:       int          (1 = planet-like, 0 = not planet-like)

    Returns tuples of (global_tensor, local_tensor, label_tensor) with shapes
    (201,), (61,), and (1,) respectively.
    """

    def __init__(self, df: pl.DataFrame) -> None:
        self.global_views = [
            torch.tensor(v, dtype=torch.float32)
            for v in df["global_view"].to_list()
        ]
        self.local_views = [
            torch.tensor(v, dtype=torch.float32)
            for v in df["local_view"].to_list()
        ]
        self.labels = [
            torch.tensor([float(lbl)], dtype=torch.float32)
            for lbl in df["label"].to_list()
        ]

    def __len__(self) -> int:
        return len(self.labels)

    def __getitem__(
        self, idx: int
    ) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
        return self.global_views[idx], self.local_views[idx], self.labels[idx]
