# IP passage audit of the logical-layer paper (2026-10-20)

**Scope:** main text (sections/*.tex) and the public supplementary. Read-only audit; nothing changed yet.
**K** = know-how (a recipe): condense to a result or move to the private supplementary. **P** = claim element of the
planned patent: stays in the paper, but must be covered by a filing *before* submission.

## Highest priority: condense or move before arXiv (know-how)

| # | Location | What it discloses | Proposed change |
|---|---|---|---|
| 1 | results_gates.tex:101 (K4) | Learned-decoder training recipe: inputs, 6–10 M training shots, training at 0.8× / 1.25× noise | Condense: "A learned inner decoder, trained on emulator data and robust to a ±25 % noise mismatch, lowers yoked CNOT error 11–25×." Move the shot counts and noise spread to the private supplement. |
| 2 | results_yoked.tex:63-65 (K2) | Adaptive-buffer rule: wait 3 rounds when calibrated failure > 0.05, costing 0.1 rounds | Condense: "An outcome-dependent buffering rule restores the perfect-readout failure at ~0.1 extra rounds per patch." Drop the threshold and wait values. |
| 3 | results_yoked.tex:108 (K2+K7) | The "dynamic compilation" rules (i)–(iv) written as an implementable recipe | Condense: "The compiler reads yoke checks through transversal-CNOT trees, decodes each patch jointly with its check, and buffers only at-risk patches." |
| 4 | discussion.tex:83-86 (K6) | Adaptive breeding rule (accept good outcomes, shift back via a lookup table; 80 %, 2.4 %, 33×) | Condense: "An adaptive, outcome-dependent breeding rule raises the three-cat source rate 33× at equal quality." |
| 5 | noise_model.tex:38-45 (K3) | Calibration procedure: 5-parameter NNLS refit, parameter list and fitted scale values | Condense: "The shift model is refitted to the full cluster per machine and regime (up to 3× change in logical failure)." Move the details to the private supplement. |
| 6 | supplementary.tex:146-154 (K5) | Full flag hook-subtraction estimator formula and derivation | Move to the private supplement; keep "flags cut the hook variance" in public. |

## Medium: condense (standard methods, still recipe-level)

| # | Location | Discloses | Change |
|---|---|---|---|
| 7 | supplementary.tex:218-234 (K7+P) | Tree construction: odd-leftover pairing, r = 3 majority, q_tree formula | Keep the q_tree formula (result); move the pairing and majority details to the private supplement. |
| 8 | supplementary.tex:178-190 (K3) | Gap→failure calibration (logistic, split-half maximum likelihood) | "The gap is mapped to a failure probability by a held-out calibration." |
| 9 | appendix.tex:41-48 (K4+K5) | Decoder hyperparameters (min-sum, 30 iterations, LSD order 0) and how flags enter the DEM | "BP-LSD with analog-reading priors"; move the details to the private supplement. |

## Keep (results or principles only)

Rows 10–13 and 17–18 of the audit:
- snake packing (effect only);
- quarter-turn relabelling;
- interval colouring as a principle;
- the flag-triggered extra round (no threshold);
- the block-level controller description;
- Hanamura source numbers (published by others).

## Claim elements: keep, but file first (P)

| # | Location | Claim element |
|---|---|---|
| 14 | results_yoked.tex:49-57; results_gates.tex:66-72 | Yoke checks read via trees of weight-2 transversal-CNOT checks, r repeated reads (q₂ values) |
| 15 | introduction.tex:67-68, 78; results_gates.tex:190; architecture.tex:34 | Coupled rings, one ring per patch row, constant 4 bus rows |
| 16 | results_gates.tex:104-108; results_yoked.tex:148; introduction.tex:78 | 3D grid yoke on time-multiplexed rings; lean / deep operating points (d = 3 / d = 5 patches) |

Note: the 4D grid yoke is not in the paper yet. If it becomes the deep operating point, add it to the filing first.

## Recommendation

1. File the claim elements (rows 14–16, plus the 4D grid if adopted) before any disclosure.
2. Apply rows 1–6 (and preferably 7–9) before arXiv; the IP team decides.
3. Keep code and data private.
