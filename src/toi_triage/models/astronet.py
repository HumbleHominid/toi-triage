"""Astronet baseline: dual-branch 1D CNN for planet/not-planet classification.

Architecture: two parallel 1D convolutional branches (global view + local view)
→ concatenation → fully connected layers → sigmoid output.

Reference: Shallue & Vanderburg 2018, arXiv:1712.05044, Section 3.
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


class AstronetBranch(nn.Module):
    """One CNN branch (global or local) consuming a single phase-folded view."""

    def __init__(
        self,
        input_length: int,
        num_conv_blocks: int = 5,
        initial_filters: int = 16,
        kernel_size: int = 5,
    ) -> None:
        # TODO: stack ConvBlock layers, doubling filters each block.
        super().__init__()
        raise NotImplementedError

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # TODO: pass through conv blocks, flatten.
        raise NotImplementedError


class Astronet(pl.LightningModule):
    """Dual-branch Astronet classifier.

    Inputs: global view (201 bins) and local view (61 bins).
    Output: scalar logit (apply sigmoid for planet probability).

    Reference: Shallue & Vanderburg 2018, arXiv:1712.05044, Figure 2.
    """

    def __init__(
        self,
        global_length: int = 201,
        local_length: int = 61,
        num_conv_blocks: int = 5,
        fc_units: list[int] | None = None,
        dropout: float = 0.5,
        lr: float = 1e-4,
    ) -> None:
        # TODO: instantiate global branch, local branch, FC head.
        super().__init__()
        raise NotImplementedError

    def forward(
        self,
        global_view: torch.Tensor,
        local_view: torch.Tensor,
    ) -> torch.Tensor:
        # TODO: pass views through branches, concat, pass through FC head.
        raise NotImplementedError

    def training_step(
        self,
        batch: tuple[torch.Tensor, ...],
        batch_idx: int,
    ) -> torch.Tensor:
        # TODO: unpack batch, forward pass, compute BCE loss, log.
        raise NotImplementedError

    def validation_step(
        self,
        batch: tuple[torch.Tensor, ...],
        batch_idx: int,
    ) -> None:
        # TODO: unpack batch, forward pass, log val_loss and val_auc.
        raise NotImplementedError

    def configure_optimizers(self) -> torch.optim.Optimizer:
        # TODO: return Adam with self.lr.
        raise NotImplementedError
