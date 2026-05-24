---
source_file: "src/toi_triage/eval/operational.py"
type: "code"
community: "Operational TOI Ranking"
location: "L1"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Operational_TOI_Ranking
---

# operational.py

## Connections
- [[TODO left-join on toi_id, filter to rows with a non-null disposition,]] - `rationale_for` [EXTRACTED]
- [[TODO merge on toi_id, sort by prob_planet descending, iterate over]] - `rationale_for` [EXTRACTED]
- [[TODO merge, filter to PC disposition, sort descending.]] - `rationale_for` [EXTRACTED]
- [[Operational evaluation top-N precision and retrospective tracking.  Measures ho]] - `rationale_for` [EXTRACTED]
- [[rank_unvetted_tois()]] - `contains` [EXTRACTED]
- [[retrospective_table()]] - `contains` [EXTRACTED]
- [[top_n_precision()]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Operational_TOI_Ranking