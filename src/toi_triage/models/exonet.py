"""ExoNet-XS: compact dual-branch 1D CNN with optional stellar-params and centroid inputs.

Architecture:
  - Two parallel ConvBranch streams (global view, local view).
  - Optional centroid branch (same ConvBranch structure, disabled when centroid=None).
  - Optional stellar-params MLP head (disabled when stellar=None).
  - Late fusion: active stream embeddings concatenated → FC head → sigmoid.

Passing centroid=None and stellar=None (light-curve-only mode) is the Block 3 baseline.

Reference: Ansdell et al. 2018, arXiv:1810.13434, Section 3.
"""

from __future__ import annotations

import torch
import torch.nn as nn
import pytorch_lightning as pl


class ConvBlock(nn.Module):
    """Single conv1d + batch norm + ReLU + max pool block."""

    def __init__(
        self,
        in_channels: int,
        out_channels: int,
        kernel_size: int,
        pool_size: int = 2,
    ) -> None:
        # TODO: define Conv1d, BatchNorm1d, ReLU, MaxPool1d layers.
        super().__init__()
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # TODO: apply conv → bn → relu → pool.
        raise NotImplementedError


class ConvBranch(nn.Module):
    """One CNN branch consuming a single phase-folded view (flux or centroid)."""

    def __init__(
        self,
        input_length: int,
        num_conv_blocks: int = 4,
        initial_filters: int = 16,
        kernel_size: int = 5,
    ) -> None:
        # TODO: stack ConvBlock layers, doubling filters each block.
        super().__init__()
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # TODO: pass through conv blocks, flatten to embedding vector.
        raise NotImplementedError


class ExoNetXS(pl.LightningModule):
    """ExoNet-XS classifier for exoplanet transit signals.

    Inputs:
      - global_view: (B, global_length)    phase-folded flux — required.
      - local_view:  (B, local_length)     phase-folded flux (transit window) — required.
      - centroid:    (B, centroid_length)  phase-folded centroid offsets — optional.
      - stellar:     (B, n_stellar_params) normalised stellar parameters — optional.

    Reference: Ansdell et al. 2018, arXiv:1810.13434, Figure 1.
    """

    def __init__(
        self,
        global_length: int = 201,
        local_length: int = 61,
        centroid_length: int = 201,
        n_stellar_params: int = 4,
        num_conv_blocks: int = 4,
        fc_units: list[int] | None = None,
        dropout: float = 0.5,
        lr: float = 1e-4,
    ) -> None:
        # TODO: instantiate global branch, local branch, centroid branch (ConvBranch),
        # and stellar MLP (Linear → ReLU → Linear). All four are always constructed;
        # centroid and stellar branches are bypassed in forward() when inputs are None.
        super().__init__()
        raise NotImplementedError

    def forward(
        self,
        global_view: torch.Tensor,
        local_view: torch.Tensor,
        centroid: torch.Tensor | None = None,
        stellar: torch.Tensor | None = None,
    ) -> torch.Tensor:
        # TODO: encode global and local views; conditionally encode centroid and stellar
        # when not None; concat active embeddings; pass through fusion FC head;
        # return scalar logit per sample.
        raise NotImplementedError

    def training_step(
        self,
        batch: tuple[torch.Tensor, ...],
        batch_idx: int,
    ) -> torch.Tensor:
        # TODO: unpack (global, local, centroid_or_None, stellar_or_None, label),
        # forward pass, compute BCE loss, log train_loss.
        raise NotImplementedError

    def validation_step(
        self,
        batch: tuple[torch.Tensor, ...],
        batch_idx: int,
    ) -> None:
        # TODO: unpack batch, forward, log val_loss and val_auc.
        raise NotImplementedError

    def configure_optimizers(self) -> torch.optim.Optimizer:
        # TODO: return Adam with self.lr.
        raise NotImplementedError
