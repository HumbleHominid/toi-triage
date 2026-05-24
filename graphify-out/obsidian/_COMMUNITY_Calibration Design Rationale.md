---
type: community
cohesion: 0.12
members: 17
---

# Calibration Design Rationale

**Cohesion:** 0.12 - loosely connected
**Members:** 17 nodes

## Members
- [[TODO bin predictions, compute accuracy and confidence per bin,]] - rationale - src/toi_triage/eval/calibration.py
- [[TODO compute bin accuracies, build a polars DataFrame of (confidence,]] - rationale - src/toi_triage/eval/calibration.py
- [[TODO divide logits by self.temperature, apply sigmoid.]] - rationale - src/toi_triage/eval/calibration.py
- [[TODO use torch.optim.LBFGS to minimise nn.BCEWithLogitsLoss]] - rationale - src/toi_triage/eval/calibration.py
- [[.__init__()_5]] - code - src/toi_triage/eval/calibration.py
- [[.fit()]] - code - src/toi_triage/eval/calibration.py
- [[.forward()_5]] - code - src/toi_triage/eval/calibration.py
- [[Calibration evaluation ECE, reliability diagrams, temperature scaling.  Referen]] - rationale - src/toi_triage/eval/calibration.py
- [[Compute the Expected Calibration Error (ECE).      Partitions predictions into n]] - rationale - src/toi_triage/eval/calibration.py
- [[Optimise temperature on validation logits to minimise BCE loss.          Args]] - rationale - src/toi_triage/eval/calibration.py
- [[Plot a calibration reliability diagram (confidence vs. accuracy per bin).      R]] - rationale - src/toi_triage/eval/calibration.py
- [[Post-hoc calibration by learning a single temperature parameter T.      Scales l]] - rationale - src/toi_triage/eval/calibration.py
- [[Return calibrated probabilities for the given logits.]] - rationale - src/toi_triage/eval/calibration.py
- [[TemperatureScaling]] - code - src/toi_triage/eval/calibration.py
- [[calibration.py]] - code - src/toi_triage/eval/calibration.py
- [[expected_calibration_error()]] - code - src/toi_triage/eval/calibration.py
- [[reliability_diagram()]] - code - src/toi_triage/eval/calibration.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Calibration_Design_Rationale
SORT file.name ASC
```
