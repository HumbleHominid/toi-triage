---
type: community
cohesion: 0.14
members: 14
---

# Phase Folding Views

**Cohesion:** 0.14 - loosely connected
**Members:** 14 nodes

## Members
- [[TODO call phase_fold, then bin_phase_curve with n_bins=GLOBAL_BINS.]] - rationale - src/toi_triage/preprocess/views.py
- [[TODO compute phase = ((time - t0)  period) mod 1, shift to -0.5, 0.5,]] - rationale - src/toi_triage/preprocess/views.py
- [[TODO compute phase_minmax from durationperiod, call phase_fold,]] - rationale - src/toi_triage/preprocess/views.py
- [[TODO use np.digitize to assign cadences to bins, compute median per bin,]] - rationale - src/toi_triage/preprocess/views.py
- [[Fold a light curve to phase coordinates in -0.5, 0.5.      Args         time]] - rationale - src/toi_triage/preprocess/views.py
- [[Median-bin a phase-sorted light curve into n_bins equal-width bins.      Empty b]] - rationale - src/toi_triage/preprocess/views.py
- [[Phase-folded light curve view generation.  Implements the dual-view representati]] - rationale - src/toi_triage/preprocess/views.py
- [[Return the 201-bin global phase-folded view.      Reference Shallue & Vanderbur]] - rationale - src/toi_triage/preprocess/views.py
- [[Return the 61-bin local phase-folded view centred on the transit.      The local]] - rationale - src/toi_triage/preprocess/views.py
- [[bin_phase_curve()]] - code - src/toi_triage/preprocess/views.py
- [[global_view()]] - code - src/toi_triage/preprocess/views.py
- [[local_view()]] - code - src/toi_triage/preprocess/views.py
- [[phase_fold()]] - code - src/toi_triage/preprocess/views.py
- [[views.py]] - code - src/toi_triage/preprocess/views.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Phase_Folding_Views
SORT file.name ASC
```
