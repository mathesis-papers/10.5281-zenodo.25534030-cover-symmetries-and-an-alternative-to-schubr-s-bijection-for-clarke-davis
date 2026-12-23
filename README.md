# Cover symmetries and an alternative to Schubr's bijection for Clarke, Davis and Higashitani's preorder polytope question

**Authors:** Haobo Ma, Wenlin Zhang

For the open question of Clarke, Davis and Higashitani (arXiv:2612.13283v1, Remark 4.4, p. 13), we give an alternative to Schubr's bijection (9 December 2026, Theorem 1.1) between two-row preorder polytope vertices and ranked posets up to isomorphism. We match column endpoints with runs of cover choices. Tracking which permutations extend across each rank gives a joint generating function for automorphism group orders and complete cover layers. It also counts vertices by the number of steps that enlarge both rows.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25534031](https://doi.org/10.5281/zenodo.25534031)
- Concept DOI: [https://doi.org/10.5281/zenodo.25534030](https://doi.org/10.5281/zenodo.25534030)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [clarke-davis-higashitani-2026-remark-44](https://mathesis-omega-research.apps.chrono-ai.fun/papers/clarke-davis-higashitani-2026-remark-44?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Cover symmetries and an alternative to Schubr's bijection for Clarke, Davis and Higashitani's preorder polytope question. Mathesis, version 1. https://doi.org/10.5281/zenodo.25534031

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0bb033f2fd238b2fc4d70d22a7274de175dda689/D5/S3/Combinatorics/Poset/PreorderPolytope/VertexPosetBijection.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0bb033f2fd238b2fc4d70d22a7274de175dda689/D5/S3/Combinatorics/Poset/PreorderPolytope/VertexPosetBijection.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0bb033f2fd238b2fc4d70d22a7274de175dda689/D5/S3/Combinatorics/Poset/PreorderPolytope/VertexPosetBijection.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0bb033f2fd238b2fc4d70d22a7274de175dda689/D5/S3/Combinatorics/Poset/PreorderPolytope/VertexPosetBijection.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/0bb033f2fd238b2fc4d70d22a7274de175dda689/D5/S3/Combinatorics/Poset/PreorderPolytope/VertexPosetBijection.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
