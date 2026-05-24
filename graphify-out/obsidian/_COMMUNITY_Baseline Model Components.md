---
type: community
cohesion: 0.17
members: 17
---

# Baseline Model Components

**Cohesion:** 0.17 - loosely connected
**Members:** 17 nodes

## Members
- [[Astronet_1]] - code - src/toi_triage/models/astronet.py
- [[AstronetBranch_1]] - code - src/toi_triage/models/astronet.py
- [[ConvBlock_1]] - code - src/toi_triage/models/astronet.py
- [[Late fusion multi-modal architecture]] - rationale - src/toi_triage/models/multimodal.py
- [[MultiModalModel_1]] - code - src/toi_triage/models/multimodal.py
- [[NotImplementedError scaffold pattern]] - rationale - src/toi_triage/preprocess/detrend.py
- [[StellarParamsHead_1]] - code - src/toi_triage/models/multimodal.py
- [[preprocess_lc]] - code - src/toi_triage/preprocess/detrend.py
- [[sigma_clip]] - code - src/toi_triage/preprocess/detrend.py
- [[spline_detrend]] - code - src/toi_triage/preprocess/detrend.py
- [[test_astronet_raises_not_implemented]] - code - tests/test_astronet.py
- [[test_conv_block_raises_not_implemented]] - code - tests/test_astronet.py
- [[test_multimodal_model_raises_not_implemented]] - code - tests/test_multimodal.py
- [[test_preprocess_lc_raises_not_implemented]] - code - tests/test_detrend.py
- [[test_sigma_clip_raises_not_implemented]] - code - tests/test_detrend.py
- [[test_spline_detrend_raises_not_implemented]] - code - tests/test_detrend.py
- [[test_stellar_params_head_raises_not_implemented]] - code - tests/test_multimodal.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Baseline_Model_Components
SORT file.name ASC
```

## Connections to other communities
- 3 edges to [[_COMMUNITY_Centroid Preprocessing]]

## Top bridge nodes
- [[test_preprocess_lc_raises_not_implemented]] - degree 2, connects to 1 community
- [[test_sigma_clip_raises_not_implemented]] - degree 2, connects to 1 community
- [[test_spline_detrend_raises_not_implemented]] - degree 2, connects to 1 community