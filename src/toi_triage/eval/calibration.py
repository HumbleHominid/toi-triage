"""Calibration evaluation: ECE, reliability diagrams, temperature scaling.

Reference: Guo et al. 2017, arXiv:1706.04599 — "On Calibration of Modern
Neural Networks."
"""

from __future__ import annotations

import numpy as np
import altair as alt
import torch
import torch.nn as nn


def expected_calibration_error(
    probs: np.ndarray,
    labels: np.ndarray,
    n_bins: int = 10,
) -> float:
    """Compute the Expected Calibration Error (ECE).

    Partitions predictions into n_bins equal-width confidence bins and
    measures the weighted mean absolute difference between mean confidence
    and empirical accuracy per bin.

    Reference: Guo et al. 2017, arXiv:1706.04599, Equation 3.

    Args:
        probs: 1-D array of predicted planet probabilities in [0, 1].
        labels: 1-D binary label array (1 = planet, 0 = not-planet).
        n_bins: Number of equal-width confidence bins.

    Returns:
        ECE as a scalar in [0, 1]. Lower is better.
    """
    # TODO: bin predictions, compute accuracy and confidence per bin,
    # weight by bin size, return weighted MAE.
    raise NotImplementedError


def reliability_diagram(
    probs: np.ndarray,
    labels: np.ndarray,
    n_bins: int = 10,
    title: str = "Reliability diagram",
) -> alt.Chart:
    """Plot a calibration reliability diagram (confidence vs. accuracy per bin).

    Reference: Guo et al. 2017, arXiv:1706.04599, Figure 1.

    Args:
        probs: Predicted probabilities.
        labels: Binary ground-truth labels.
        n_bins: Number of confidence bins.
        title: Figure title string.

    Returns:
        Altair Chart with the reliability diagram.
    """
    # TODO: compute bin accuracies, build a polars DataFrame of (confidence,
    # accuracy, count) per bin, layer an alt.Chart bar mark with a diagonal
    # perfect-calibration reference line, annotate with ECE.
    raise NotImplementedError


class TemperatureScaling(nn.Module):
    """Post-hoc calibration by learning a single temperature parameter T.

    Scales logits as logit / T before applying softmax/sigmoid. T is
    optimised on a held-out validation set by minimising NLL.

    Reference: Guo et al. 2017, arXiv:1706.04599, Section 3.3.
    """

    def __init__(self) -> None:
        super().__init__()
        self.temperature = nn.Parameter(torch.ones(1))

    def forward(self, logits: torch.Tensor) -> torch.Tensor:
        """Return calibrated probabilities for the given logits."""
        # TODO: divide logits by self.temperature, apply sigmoid.
        raise NotImplementedError

    def fit(
        self,
        logits: torch.Tensor,
        labels: torch.Tensor,
        lr: float = 0.01,
        max_iter: int = 50,
    ) -> "TemperatureScaling":
        """Optimise temperature on validation logits to minimise BCE loss.

        Args:
            logits: Raw model output logits from the validation set.
            labels: Binary ground-truth labels for the validation set.
            lr: Learning rate for LBFGS optimiser.
            max_iter: Maximum LBFGS iterations.

        Returns:
            self (fitted).
        """
        # TODO: use torch.optim.LBFGS to minimise nn.BCEWithLogitsLoss
        # with respect to self.temperature only.
        raise NotImplementedError
