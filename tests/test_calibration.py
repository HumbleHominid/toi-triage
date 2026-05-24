"""Tests for src/eval/calibration.py."""

from __future__ import annotations

import numpy as np
import pytest

from toi_triage.eval import calibration


def test_ece_raises_not_implemented() -> None:
    probs = np.array([0.1, 0.9, 0.4, 0.7])
    labels = np.array([0, 1, 0, 1])
    with pytest.raises(NotImplementedError):
        calibration.expected_calibration_error(probs, labels)


def test_reliability_diagram_raises_not_implemented() -> None:
    probs = np.array([0.1, 0.9, 0.4, 0.7])
    labels = np.array([0, 1, 0, 1])
    with pytest.raises(NotImplementedError):
        calibration.reliability_diagram(probs, labels)


def test_temperature_scaling_forward_raises_not_implemented() -> None:
    import torch

    ts = calibration.TemperatureScaling()
    logits = torch.tensor([0.5, -0.3, 1.2])
    with pytest.raises(NotImplementedError):
        ts(logits)
