---
source_file: "src/toi_triage/eval/calibration.py"
type: "code"
community: "Calibration Design Rationale"
location: "L1"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Calibration_Design_Rationale
---

# calibration.py

## Connections
- [[TODO bin predictions, compute accuracy and confidence per bin,]] - `rationale_for` [EXTRACTED]
- [[TODO compute bin accuracies, build a polars DataFrame of (confidence,]] - `rationale_for` [EXTRACTED]
- [[TODO divide logits by self.temperature, apply sigmoid.]] - `rationale_for` [EXTRACTED]
- [[TODO use torch.optim.LBFGS to minimise nn.BCEWithLogitsLoss]] - `rationale_for` [EXTRACTED]
- [[Calibration evaluation ECE, reliability diagrams, temperature scaling.  Referen]] - `rationale_for` [EXTRACTED]
- [[TemperatureScaling]] - `contains` [EXTRACTED]
- [[expected_calibration_error()]] - `contains` [EXTRACTED]
- [[reliability_diagram()]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Calibration_Design_Rationale