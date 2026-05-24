---
type: community
cohesion: 0.18
members: 11
---

# Star-Disjoint Splits

**Cohesion:** 0.18 - loosely connected
**Members:** 11 nodes

## Members
- [[TODO compute pairwise set intersections; raise with a descriptive]] - rationale - src/toi_triage/data/splits.py
- [[TODO shuffle unique star IDs with seed, slice into valtesttrain]] - rationale - src/toi_triage/data/splits.py
- [[TODO slice df by time thresholds, then call _assert_disjoint.]] - rationale - src/toi_triage/data/splits.py
- [[Raise ValueError if any star ID appears in more than one split.      Args]] - rationale - src/toi_triage/data/splits.py
- [[Split a DataFrame chronologically train  val_cutoff = val  test_cutoff = te]] - rationale - src/toi_triage/data/splits.py
- [[Split a TCETOI DataFrame into trainvaltest with no shared star IDs.      Assi]] - rationale - src/toi_triage/data/splits.py
- [[Star-disjoint and time-based dataset splits.  IMPORTANT Never use random row sp]] - rationale - src/toi_triage/data/splits.py
- [[_assert_disjoint()]] - code - src/toi_triage/data/splits.py
- [[splits.py]] - code - src/toi_triage/data/splits.py
- [[star_disjoint_split()]] - code - src/toi_triage/data/splits.py
- [[time_based_split()]] - code - src/toi_triage/data/splits.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Star-Disjoint_Splits
SORT file.name ASC
```
