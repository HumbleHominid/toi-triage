---
type: community
cohesion: 0.25
members: 8
---

# Centroid View Generation

**Cohesion:** 0.25 - loosely connected
**Members:** 8 nodes

## Members
- [[TODO call preprocess.views.phase_fold and bin_phase_curve on]] - rationale - src/toi_triage/preprocess/centroids.py
- [[TODO compute mean centroid position using out-of-transit cadences,]] - rationale - src/toi_triage/preprocess/centroids.py
- [[Centroid offset time series preprocessing.  Centroid motion during transit indic]] - rationale - src/toi_triage/preprocess/centroids.py
- [[Return a phase-folded, binned centroid offset time series.      Follows the same]] - rationale - src/toi_triage/preprocess/centroids.py
- [[Return the time series of centroid displacement from its out-of-transit mean.]] - rationale - src/toi_triage/preprocess/centroids.py
- [[centroid_view()]] - code - src/toi_triage/preprocess/centroids.py
- [[centroids.py]] - code - src/toi_triage/preprocess/centroids.py
- [[compute_centroid_offsets()]] - code - src/toi_triage/preprocess/centroids.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Centroid_View_Generation
SORT file.name ASC
```
