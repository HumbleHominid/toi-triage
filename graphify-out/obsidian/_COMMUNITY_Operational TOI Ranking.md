---
type: community
cohesion: 0.18
members: 11
---

# Operational TOI Ranking

**Cohesion:** 0.18 - loosely connected
**Members:** 11 nodes

## Members
- [[TODO left-join on toi_id, filter to rows with a non-null disposition,]] - rationale - src/toi_triage/eval/operational.py
- [[TODO merge on toi_id, sort by prob_planet descending, iterate over]] - rationale - src/toi_triage/eval/operational.py
- [[TODO merge, filter to PC disposition, sort descending.]] - rationale - src/toi_triage/eval/operational.py
- [[Build a retrospective table comparing past predictions to ground truth.      Des]] - rationale - src/toi_triage/eval/operational.py
- [[Compute precision@N for the ranked TOI predictions against TFOPWG dispositions.]] - rationale - src/toi_triage/eval/operational.py
- [[Merge TOI metadata with predictions and return them sorted by planet probability]] - rationale - src/toi_triage/eval/operational.py
- [[Operational evaluation top-N precision and retrospective tracking.  Measures ho]] - rationale - src/toi_triage/eval/operational.py
- [[operational.py]] - code - src/toi_triage/eval/operational.py
- [[rank_unvetted_tois()]] - code - src/toi_triage/eval/operational.py
- [[retrospective_table()]] - code - src/toi_triage/eval/operational.py
- [[top_n_precision()]] - code - src/toi_triage/eval/operational.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Operational_TOI_Ranking
SORT file.name ASC
```
