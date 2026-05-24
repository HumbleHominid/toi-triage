---
source_file: "src/toi_triage/models/multimodal.py"
type: "code"
community: "Multimodal Model"
location: "L1"
tags:
  - graphify/code
  - graphify/EXTRACTED
  - community/Multimodal_Model
---

# multimodal.py

## Connections
- [[TODO define Linear → ReLU → Linear layers.]] - `rationale_for` [EXTRACTED]
- [[TODO encode each stream, concat embeddings, pass through fusion head.]] - `rationale_for` [EXTRACTED]
- [[TODO instantiate global branch, local branch, centroid branch]] - `rationale_for` [EXTRACTED]
- [[TODO pass through MLP.]] - `rationale_for` [EXTRACTED]
- [[TODO return Adam with self.lr.]] - `rationale_for` [EXTRACTED]
- [[TODO unpack (global, local, centroid, stellar, label), forward, BCE loss.]] - `rationale_for` [EXTRACTED]
- [[TODO unpack, forward, log val_loss and val_auc.]] - `rationale_for` [EXTRACTED]
- [[Multi-modal model Astronet + stellar parameters + centroid head, late fusion.]] - `rationale_for` [EXTRACTED]
- [[MultiModalModel]] - `contains` [EXTRACTED]
- [[StellarParamsHead]] - `contains` [EXTRACTED]

#graphify/code #graphify/EXTRACTED #community/Multimodal_Model