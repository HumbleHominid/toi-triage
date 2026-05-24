---
type: community
cohesion: 0.12
members: 22
---

# Interactive Dashboard

**Cohesion:** 0.12 - loosely connected
**Members:** 22 nodes

## Members
- [[TODO display summary metrics (overall accuracy, precision@N),]] - rationale - src/toi_triage/dashboard/app.py
- [[TODO merge and filter to PC disposition, add st.sidebar filters,]] - rationale - src/toi_triage/dashboard/app.py
- [[TODO read dataexternaltoi_catalog.csv]] - rationale - src/toi_triage/dashboard/app.py
- [[TODO read dataprocessedpredictions.csv]] - rationale - src/toi_triage/dashboard/app.py
- [[TODO read dataprocessedretrospective.csv]] - rationale - src/toi_triage/dashboard/app.py
- [[TODO st.text_input for TIC ID, filter predictions + catalog, plot]] - rationale - src/toi_triage/dashboard/app.py
- [[Load retrospective comparison table from dataprocessedretrospective.csv.]] - rationale - src/toi_triage/dashboard/app.py
- [[Load the cached TOI catalog from dataexternaltoi_catalog.csv.      Returns]] - rationale - src/toi_triage/dashboard/app.py
- [[Load the latest model predictions from dataprocessedpredictions.csv.      Retu]] - rationale - src/toi_triage/dashboard/app.py
- [[Render the TIC ID lookup panel.      Shows phase-folded global and local views,]] - rationale - src/toi_triage/dashboard/app.py
- [[Render the ranked unvetted-TOI queue panel.      Displays unvetted TOIs sorted b]] - rationale - src/toi_triage/dashboard/app.py
- [[Render the retrospective panel comparing past predictions to ground truth.]] - rationale - src/toi_triage/dashboard/app.py
- [[Run the Streamlit dashboard.]] - rationale - src/toi_triage/dashboard/app.py
- [[Streamlit dashboard TIC ID lookup, ranked unvetted-TOI queue, retrospective.  T]] - rationale - src/toi_triage/dashboard/app.py
- [[app.py]] - code - src/toi_triage/dashboard/app.py
- [[load_predictions()]] - code - src/toi_triage/dashboard/app.py
- [[load_retrospective()]] - code - src/toi_triage/dashboard/app.py
- [[load_toi_catalog()]] - code - src/toi_triage/dashboard/app.py
- [[main()]] - code - src/toi_triage/dashboard/app.py
- [[panel_ranked_queue()]] - code - src/toi_triage/dashboard/app.py
- [[panel_retrospective()]] - code - src/toi_triage/dashboard/app.py
- [[panel_tic_lookup()]] - code - src/toi_triage/dashboard/app.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Interactive_Dashboard
SORT file.name ASC
```
