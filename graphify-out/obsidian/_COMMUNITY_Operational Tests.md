---
type: community
cohesion: 0.40
members: 5
---

# Operational Tests

**Cohesion:** 0.40 - moderately connected
**Members:** 5 nodes

## Members
- [[Tests for srcevaloperational.py.]] - rationale - tests/test_operational.py
- [[test_operational.py]] - code - tests/test_operational.py
- [[test_rank_unvetted_tois_raises_not_implemented()]] - code - tests/test_operational.py
- [[test_retrospective_table_raises_not_implemented()]] - code - tests/test_operational.py
- [[test_top_n_precision_raises_not_implemented()]] - code - tests/test_operational.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Operational_Tests
SORT file.name ASC
```
