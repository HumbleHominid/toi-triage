---
type: community
cohesion: 0.09
members: 25
---

# Multimodal Model

**Cohesion:** 0.09 - loosely connected
**Members:** 25 nodes

## Members
- [[TODO define Linear → ReLU → Linear layers.]] - rationale - src/toi_triage/models/multimodal.py
- [[TODO encode each stream, concat embeddings, pass through fusion head.]] - rationale - src/toi_triage/models/multimodal.py
- [[TODO instantiate global branch, local branch, centroid branch]] - rationale - src/toi_triage/models/multimodal.py
- [[TODO pass through MLP.]] - rationale - src/toi_triage/models/multimodal.py
- [[TODO return Adam with self.lr.]] - rationale - src/toi_triage/models/multimodal.py
- [[TODO unpack (global, local, centroid, stellar, label), forward, BCE loss.]] - rationale - src/toi_triage/models/multimodal.py
- [[TODO unpack, forward, log val_loss and val_auc.]] - rationale - src/toi_triage/models/multimodal.py
- [[.__init__()_1]] - code - src/toi_triage/models/multimodal.py
- [[.__init__()]] - code - src/toi_triage/models/multimodal.py
- [[.configure_optimizers()]] - code - src/toi_triage/models/multimodal.py
- [[.forward()_1]] - code - src/toi_triage/models/multimodal.py
- [[.forward()]] - code - src/toi_triage/models/multimodal.py
- [[.training_step()]] - code - src/toi_triage/models/multimodal.py
- [[.validation_step()]] - code - src/toi_triage/models/multimodal.py
- [[Late-fusion multi-modal classifier for exoplanet transit signals.      Inputs]] - rationale - src/toi_triage/models/multimodal.py
- [[Multi-modal model Astronet + stellar parameters + centroid head, late fusion.]] - rationale - src/toi_triage/models/multimodal.py
- [[MultiModalModel]] - code - src/toi_triage/models/multimodal.py
- [[Small MLP that embeds the stellar parameters vector.]] - rationale - src/toi_triage/models/multimodal.py
- [[StellarParamsHead]] - code - src/toi_triage/models/multimodal.py
- [[Tests for srcmodelsmultimodal.py.]] - rationale - tests/test_multimodal.py
- [[multimodal.py]] - code - src/toi_triage/models/multimodal.py
- [[test_multimodal.py]] - code - tests/test_multimodal.py
- [[test_multimodal_import()]] - code - tests/test_multimodal.py
- [[test_multimodal_model_raises_not_implemented()]] - code - tests/test_multimodal.py
- [[test_stellar_params_head_raises_not_implemented()]] - code - tests/test_multimodal.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Multimodal_Model
SORT file.name ASC
```

## Connections to other communities
- 2 edges to [[_COMMUNITY_AstroNet Model]]

## Top bridge nodes
- [[MultiModalModel]] - degree 9, connects to 1 community
- [[StellarParamsHead]] - degree 6, connects to 1 community