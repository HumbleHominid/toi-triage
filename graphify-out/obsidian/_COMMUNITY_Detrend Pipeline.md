---
type: community
cohesion: 0.18
members: 11
---

# Detrend Pipeline

**Cohesion:** 0.18 - loosely connected
**Members:** 11 nodes

## Members
- [[TODO call sigma_clip then spline_detrend.]] - rationale - src/toi_triage/preprocess/detrend.py
- [[TODO iteratively mask cadences where flux - median  sigma  std]] - rationale - src/toi_triage/preprocess/detrend.py
- [[TODO place knots at regular intervals via scipy.interpolate.LSQUnivariateSpli]] - rationale - src/toi_triage/preprocess/detrend.py
- [[Apply sigma clipping then spline detrending in one call.      Args         time]] - rationale - src/toi_triage/preprocess/detrend.py
- [[Fit and divide out a piecewise cubic spline to remove long-term trends.      Pro]] - rationale - src/toi_triage/preprocess/detrend.py
- [[PDCSAP light curve detrending sigma clipping and spline normalisation.]] - rationale - src/toi_triage/preprocess/detrend.py
- [[Remove outlier cadences beyond sigma standard deviations from the median.      A]] - rationale - src/toi_triage/preprocess/detrend.py
- [[detrend.py]] - code - src/toi_triage/preprocess/detrend.py
- [[preprocess_lc()]] - code - src/toi_triage/preprocess/detrend.py
- [[sigma_clip()]] - code - src/toi_triage/preprocess/detrend.py
- [[spline_detrend()]] - code - src/toi_triage/preprocess/detrend.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Detrend_Pipeline
SORT file.name ASC
```
