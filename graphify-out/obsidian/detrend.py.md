---
source_file: "src/toi_triage/preprocess/detrend.py"
type: "code"
community: "Detrend Pipeline"
location: "L1"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Detrend_Pipeline
---

# detrend.py

## Connections
- [[TODO call sigma_clip then spline_detrend.]] - `rationale_for` [EXTRACTED]
- [[TODO iteratively mask cadences where flux - median  sigma  std]] - `rationale_for` [EXTRACTED]
- [[TODO place knots at regular intervals via scipy.interpolate.LSQUnivariateSpli]] - `rationale_for` [EXTRACTED]
- [[PDCSAP light curve detrending sigma clipping and spline normalisation.]] - `rationale_for` [EXTRACTED]
- [[preprocess_lc()]] - `contains` [EXTRACTED]
- [[sigma_clip()]] - `contains` [EXTRACTED]
- [[spline_detrend()]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Detrend_Pipeline