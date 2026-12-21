> **CORRECTED/ANNOTATED 2026-11-19 (audit sec. 7 item 21; DO NOT FORWARD before correction): superseded evidence in this draft: (a) l.113, 154-156, 171-173: "0.15x / 0.25x" and "0.18-0.29x" are PRE-FIX (old priors); post-fix per-read ratio at 20/0.10 = 0.180 [0.171, 0.190] natural windows, matched 0.201, and 0.340 [0.320, 0.360] at 22/0.15 (docs/results.md superseded index, decisions.md 2026-11-19 09:12; hard decoding, d3); (b) l.114, 119-120, 131-150, 160-162: U2 transfer ratios and the "39-80 %" cell-1 figure are pre-fix, not re-run, d5 cells carry no distance content; (c) l.167: the 1e-6 yardstick is a reference, not a target (user 2026-11-19 08:07); (d) l.243-244: 5b is now measured (C6 pi r = 0.561 / 0.917, Opus check pending); (e) l.254-255: the "10-80x" basis of 5c is NOT supported: measured selection gain at the read ~1.0-1.1x, scores without ranking power (C7 Stage A, 2026-11-19). Line numbers as cited by the audit, may have drifted; text below unchanged.**

# Invention disclosure (DRAFT for the IP team) — passive Bell-coupled parity reads and gate teleportation on coupled quad-rail-lattice processors

CONFIDENTIAL. Internal draft prepared 2026-11-15 by the coordinator (Claude) for the user (inventor contact) to pass to the
IP team. Not a legal document; no patentability opinion is given here. Do not share outside OptQC. No public disclosure
(paper, talk, preprint, slides, external messages) of the content below before the IP team decides; Europe has no grace
period. Numbers are simulation results (labelled) for a future machine, not measurements.

Last update 2026-11-17 04:09 (features 5d C-net magic factory, 5e SIMD factory on BB-block logicals, 5f decoder-prior note; evidence note in section 5; dates in section 9). Previous: 2026-11-16 13:10 (feature 5c resource selection without storage in section 8, date record in section 9; feature 5b passive CSS Clifford resources in section 8, date record in section 9; d5 transfer and outer-code requirement in section 5; U3 passive parity read vs the best CNOT read in section 5; U2 stages B/C in section 5; sign lift extended to BB / 2D-yoke / tesseract codes in section 4; sign lift in sections 4, 8, 9; C-net construction in sections 4, 6, 8, 9; U2 stage A result in sections 4, 5, 6, 8, 9; preliminary patent scan in sections 7-8).

## 1. Field
Fault-tolerant quantum computing on time-multiplexed continuous-variable optical processors (quad-rail lattice, QRL, as in
the MoQuren processor) with Gottesman-Kitaev-Preskill (GKP) qubits and all-optical feedforward (AOFF), using surface-code
patches on several coupled processors (one patch row per processor, processors linked by optical routers at matched time
bins).

## 2. Problem
Reading a parity (stabilizer) of several encoded patches, or applying a logical two-patch gate, normally uses active
two-mode gates (CNOT / CZ) between the data and an ancilla resource. On the QRL our simulations show that:
- every active two-mode gate leaves a damage floor on the modes it touches that also reaches the other check type, and
  every additional long-delay-line pass adds noise to all waiting modes (mechanisms M1-M4 of our mechanism map);
- if the resource that carries the parity is itself made with active CNOTs, the logical damage of those CNOTs follows the
  resource into the data patches when the resource is consumed (mechanism M14, independently checked): a hybrid read with
  CNOT-made resources loses to the bare d=3 surface code by more than ~50x (Tier 1, 20 dB / Delta 0.10), and full
  (Knill-type) verification of such resources does not rescue it, because the verification itself needs CNOTs.
So the active gates themselves are the limit, not their placement.

## 3. Idea (summary)
Remove all active two-mode gates from the data path and from the resource preparation:
(a) couple data patches to prepared resources, or to each other, only through PASSIVE beam-splitter Bell measurements at
    matched time bins of coupled QRL processors (homodyne readout of both quadratures, analog values kept);
(b) prepare the parity-carrying resources CNOT-free: beam-splitter Bell pairs between patches, and GHZ-type resources grown
    by passive fusions, used ("fuse and use") with near-zero storage rows between preparation and consumption;
(c) select / weight resources and outcomes with the analog information of the homodyne readings (analog post-selection
    and soft decoding).
Two uses:
- U1 parity reads of outer / yoked codes over surface patches (teleportation-based read);
- U2a passive transfer of a logical surface patch between processors by teleportation through the passive Bell pair
  (Bell pair + Bell measurement + Pauli frame; no CNOT anywhere; also a Knill-type error-correction step);
- U2b nonlocal CNOT between patches on different processors: one passive Bell pair plus a LOCAL transversal CNOT on each
  side (a CNOT by teleportation cannot be fully passive); replaces the link-crossing transversal CNOT and reduces the
  link ports needed (evaluation planned).

## 3b. Why this is native to the QRL (user, 2026-11-15)
On a quad-rail lattice every operation is already measurement-based: the machine's native primitives are beam splitters
and homodyne detection, and gates are realised by teleportation through the cluster. A two-mode entangling gate (CZ /
CNOT) costs extra teleportation steps through finitely squeezed modes and leaves a damage floor (M1-M4, M14). A Bell
measurement against a beam-splitter Bell pair uses only the native primitives (beam splitter + homodyne + Pauli frame)
and no entangling gate. Fully passive logical operations by teleportation (patch transfer, U2a; parity reads with
CNOT-free resources, U1) are therefore a distinction native to this architecture, not an add-on.
Precision (pre-flight 2026-11-15, derivation): "passive" means no entangling gate, not noise-free. On the QRL a beam
splitter is itself a macronode operation and carries the cluster's gate noise; a Bell measurement doubles the homodyne
noise on the measured combination (2 v_hd). U2b in minimal form uses one local CNOT row (A->R1 and R2->B together, R1
read in Z, R2 in X, Pauli-frame corrections only); its expected value is RANGE (non-adjacent patches), not lower error
(estimate: 1.5-3x the transversal CNOT for adjacent patches). It does not solve the T-gadget 4-port issue (reusing the
measured magic patch's rings does).

## 4. Embodiment details we can describe today
- Hardware: coupled QRL processors, short delay loop + long delay line per processor, router links joining short-delay
  paths at matched bins; transversal operations pair ring r of patch A with ring r of patch B (assumed 2 x d ladder,
  3-4 link ports per machine; the T gadget needs 4 in our layout).
- Passive Bell coupling: one beam splitter (transmission eta_BS, phase error theta) per data-resource mode pair at matched
  bins, followed by homodyne detection; the measured values feed the Pauli frame and the decoder as analog priors.
- Resource side: beam-splitter Bell pair between two patches (cell 1); GHZ_3/4 from passive fusions with storage rows as a
  parameter (cell 2).
- Freshness: resources consumed within ~0 storage rows (4 rows of waiting cost x10-200 in teleport failure, Bell4 study).
  For the patch transfer (U2a) zero storage is a hard requirement: one storage row between Bell-pair generation and use
  makes the transfer worse than the CNOT route (section 5).
- Preferred embodiment of U2a (from the stage-A result): a dedicated physical beam splitter on the link between the
  processors, with demonstrated-class parameters (transmission ~0.995, phase error 2-5 mrad; assumed); the Bell pair is
  generated and consumed synchronously (no storage row); link leg at least one short hop.
- Detection: effective homodyne efficiency >= 0.95-0.99 (phase-sensitive pre-amplification possible).
- Parity resource without fusion or squeezing ("C-net", derivation, checked on a stabilizer simulator over all 256
  outcome branches; not yet simulated with noise): per mode position k of the patches, 8 beam-splitter Bell pairs
  (A_i, a_i), (B_i, b_i), i = 1..4, from 16 GKP qunaughts. The 8 partner modes a_i, b_i are measured jointly in the
  stabilizer basis of the parity resource {Z_ai Z_bi (4), X_ai X_bi X_aj X_bj (3), Z_b1 Z_b2 Z_b3 Z_b4 (1)} by ONE
  passive linear-optical network: a 50:50 beam splitter on each (a_i, b_i) pair, whose difference port is q-homodyned and
  whose sum port feeds a 4-port Hadamard network (2 beam-splitter layers); its sum output is q-homodyned, the other three
  are p-homodyned (5 q- and 3 p-homodynes in total; the q- and p-measured subspaces are exactly orthogonal, so the same
  real orthogonal matrix acts on q and p, i.e. the network is passive). The far ends A_i, B_i then carry the parity
  resource (Choi state of the weight-4 parity projector) with a Pauli frame given by the outcomes. Properties: only beam
  splitters, homodyne detectors and classical Pauli-frame bookkeeping; no fusion of delivered modes, no inline or offline
  squeezing, no physical feed-forward displacement; every delivered mode is the unfused end of a Bell pair on the square
  GKP lattice; depth 1 (Bell pairs) + 3 beam-splitter layers on the partners only; 8 Bell pairs per position is the
  minimum for "Bell pairs + measurement". Applied transversally at all d^2 mode positions (144 qunaughts per weight-4
  resource at d = 3), followed by at least one inner surface-code round on the A halves (required so that the Bell
  measurement keeps the data's single-patch detectors), it gives the resource of the teleported parity read (U1).
- Variants: (i) fusion-based ("C-hub"): Bell pairs (A_i, B_i) and (A'_i, h_i), type-I fusion of A_i with A'_i, the h_i
  fused into a measured hub; (ii) a fused (rectangular-lattice) A half can be Bell-measured against a square data mode
  passively with an unbalanced beam splitter of transmissivity 2/3, without squeezing; (iii) [conjecture] measuring the
  partners of all d^2 positions in the full encoded-resource basis could replace the inner round on the A halves.
- Outer codes for multi-check resources ("sign lift"): a resource that imposes several checks at once (a whole sector,
  or the outer-code-encoded Bell pair, so that each data patch is teleported once per cycle) stays PASSIVE only if the
  q-measured (Z-check) and p-measured (X-check) combinations of partner modes are exactly orthogonal as real vectors.
  Overlapping X and Z checks share an even number of qubits, so 0/1 coefficients are not orthogonal; the condition is that
  the checks admit +-1 signs with signed H_X H_Z^T = 0 over the integers (an integer lift of the code's chain complex).
  Checked [derivation: GF(2) solve, integer verification]: a lift exists for the rotated surface code (d = 3, 5), the
  weight-4 sparse yoked code [[16,2,4]], the weight-8 sparse yoked code [[512,174,8]], the 2D yoked code with 8 x 8 patches
  [[64,34,4]], the [[16,6,4]] tesseract code and the weight-6 bivariate-bicycle codes [[72,12,6]], [[90,8,10]],
  [[144,12,12]] (explicit signed form; checked 2026-11-16). A first lower-bound ranking against the surface code at equal
  target (free reads) leaves the high-rate weight-6 / weight-8 codes in contention and rules out [[16,2,4]] at low targets
  [derivation + extrapolated inputs; read damage not yet included]. Codes built as products
  of chain complexes (hypergraph products, toric-type codes) have such a lift by construction. Noise sets the check
  weight [conjecture, Gaussian rounding model]: the parity bit of a weight-w check carries w times the partner variance;
  at ~0.02 per mode (20 dB / Delta 0.10, BS 0.995 / 2 mrad, homodyne 0.99) the bit error is ~1.7e-3 at w = 4 and ~2.7e-2
  at w = 8, so the preferred outer codes have weight <= 4 checks, low degree and a sign lift ([[16,2,4]] is the example).
- Decoding: BP-LSD with per-shot analog priors (Hodoqi), Knill-split sources.

Corrections 2026-11-17 (supersede statements in sections 3b, 4 and 5 where they differ; kept in place for the record):
(a) The T gadget fits 3 link ports per processor with an on-demand |Y> layout (TP3, provisional), so "the T gadget needs 4" no longer holds.
(b) Weight: the frontier outer code is now BB [[144,12,12]] with weight-6 checks (C1 weight-6 rows, frame error 8.1e-4 per position at
    20/0.10); the "weight <= 4, [[16,2,4]] as example" preference rested on a superseded Gaussian estimate.
(c) Homodyne efficiency: 0.95 fails at every check weight; the requirement is ~0.99.
(d) The fair headline comparison is CS-2b′ at equal data windows, 0.18-0.29x the best CNOT read (not the unmatched 0.15x / 0.25x), and
    all such numbers predate the decoder-prior fix (feature 5f), i.e. they are pessimistic for the passive route.

## 5. Evidence so far (numerical evidence, simulation; AOFF idealized; beam-splitter parameters ASSUMED)
- M14 (CNOT-made resources fail): hybrid [[16]] read loses by > ~50x to bare d=3; full verification needs CNOT damage
  < ~3e-5 per patch per class (~60x below d=3) to close the gap.
- Cell 1, passive BS Bell pair between two d=3 patches (joint engine, coupled, stored calibration, 2026-11-15): removes
  39-80 % of the transversal-CNOT excess. Best arm (eta_BS 0.99, 10 mrad, r=1): pair term per teleport per class
  X 0.72e-3 [95 % upper 0.84e-3] / Z 0.94e-3 [1.07e-3] at 22 dB / Delta 0.15; X 0.91e-3 [1.04e-3] / Z 1.51e-3 [1.66e-3] at
  20 dB / Delta 0.10. Pre-registered pass rule (<= 1e-3 per teleport per class, 95 % upper, both points, incl. teleport
  and age) NOT yet met: a near miss; X at 22/0.15 passes.
- Cell 2, GHZ requirement (mode-level shift model, upper bounds): storage limits, not fusion noise. With 0 storage rows
  weight-4 GHZ leaves give per-teleport <~3e-8 (20/0.10) / <~4e-6 (22/0.15); with 1 storage row per fusion stage GHZ_8
  modes reach 0.1-0.6 per-mode error. The passive fusion step itself is not yet simulated at circuit level.
- Composed estimate for a full CNOT-free read vs bare d=3: 0.2-3x (conjecture, not yet computed).
- U2 stage A, decision cells (2026-11-15 21:36; shift-model executor on the validated compiler/executor/decoder framework,
  golden-gated against the joint engine; d=3, 20 dB / Delta 0.10, link leg >= one short hop, dedicated link BS, AOFF
  idealized, BP-LSD with analog priors; >= 1089 failures per group, 550,000 shots per cell; ratios by bootstrap, 95 %).
  U2a passive patch transfer vs the one-CNOT move, zero storage, per transfer:
  | BS arm (assumed) | Z total: transfer / move | X total: transfer / move | Z+X vs move |
  |---|---|---|---|
  | demonstrated 0.995 / 2 mrad | 3.7e-3 / 1.3e-2 (0.28x) | 2.09e-3 / 2.22e-3 (<= 1.02x) | ~0.38x |
  | demonstrated 0.995 / 5 mrad | 3.9e-3 / 1.3e-2 (0.30x) | 2.14e-3 / 2.22e-3 (<= 1.04x) | ~0.39x |
  | near-perfect 0.999 / 1 mrad | 3.5e-3 / 1.3e-2 (0.27x) | 1.88e-3 / 2.22e-3 (<= 0.92x) | ~0.35x |
  | near-perfect 0.9999 / 0.5 mrad | 3.4e-3 / 1.3e-2 (0.26x) | 1.83e-3 / 2.22e-3 (<= 0.89x) | ~0.34x |
  (X-sector values in parentheses are 95 % upper bounds of the total-error ratio.) Excess over matched memory: in Z the
  transfer adds 0.4-0.6e-3 against 9.7e-3 for the move (ratio <= 0.06-0.08); in X both excesses are small (transfer
  1.1e-4, 95 % interval [-5e-5, 2.8e-4], vs move 2.4e-4) and the simulation cannot separate them. Conclusion (accepted by
  the user 2026-11-15 22:16): the passive transfer is worth using with demonstrated-class beam splitters, at about 0.4x
  the error of the CNOT route per transfer, provided there is no storage. With one storage row the X total rises to
  1.6-1.9x the move at every BS arm (Z+X still ~0.7x), so storage is excluded.
  U2b nonlocal CNOT (Bell pair + local CNOTs) vs the transversal link CNOT: 1.3-1.6x (95 % upper) at every arm; not lower
  error. Its value is reach (CNOT between non-adjacent patches without moving them).
  Stage B (2026-11-16, same framework): at 22 dB / Delta 0.15 the transfer gives Z 0.37x / X 1.09x (95 % upper 1.21) /
  Z+X ~0.49x with the demonstrated BS; with the optimistic link leg both sectors win (Z 0.21x, X 0.72x). Requirement:
  transmission >= 0.995 keeps X even (0.94-0.96x, <= 1.04 upper); phase error <= ~5 mrad harmless, 10 mrad costs ~12 % in
  X; at 0.99 transmission X is 1.14-1.29x while Z+X stays ~0.5x. A BS inside the cluster instead of a dedicated link BS
  costs ~4x in X. With storage, d = 5 behaves as d = 3 (X 1.6-2.4x): storage stays excluded.
  Stage C (CNOT-free Bell pair between two patches): the beam-splitter pair removes 86-100 % of the CNOT-made pair's
  excess over memory at every point and arm; with the demonstrated BS its excess is <= 1.2e-3 (95 % upper, worst case
  20 dB / Delta 0.10 Z) and <= 6e-4 elsewhere.
- Passive parity read with the C-net resource (U3, 2026-11-16; d = 3, demonstrated BS 0.995 / 2 mrad, calibrated homodynes,
  soft frame-bit decoding): per read, the failure probability (data damage or wrong parity, per shot) is 0.15x that of the
  best CNOT-based read on the same simulated machine at 20 dB / Delta 0.10 (95 % upper 0.16; Z 0.12x, X 0.22x) and 0.25x at
  22 dB / Delta 0.15 (upper 0.27). The CNOT read is a sequential walk with a flag and a QEC round on every patch after each
  CNOT; it has twice the data rounds, so the ratio is ~10 % favourable to the passive read. The resource alone delivers
  ~5e-3 (Z) / ~1e-3 (X) error per weight-4 resource; homodyne efficiency >= 0.99 is required.
- Distance 5 (2026-11-16, zero storage, demonstrated BS): the passive patch transfer keeps its advantage in Z (0.31x /
  0.35x the one-CNOT move at 20 dB / Delta 0.10 and 22 dB / Delta 0.15) and in Z+X (0.34x / 0.41x); X is even at 20 / 0.10
  (0.97x) and a small loss at 22 / 0.15 (1.23x, +1.1e-4 absolute).
- Outer codes read passively (2026-11-16, estimate, hard outer decoding, inner distance 3): with the measured read
  channel no high-rate outer code beats the plain surface code yet; a bivariate-bicycle [[144,12,12]] code would need
  ~6x less data damage per teleport (<= ~4e-4) and a genuine parity misread <= ~1.3e-3. With CNOT-based reads such codes
  are out of reach: with the best CNOT-based read every such code tested is above threshold (same estimate);
  the passive read brings [[144,12,12]] to within ~16x of 1e-6 and makes the requirement concrete. Soft outer decoding is being evaluated.

Note 2026-11-17 (applies to every number above measured before this date): the decoder used mis-set analog priors for the
passive Bell readings (feature 5f). The passive side of every passive / CNOT comparison is therefore pessimistic. Re-measurement
with corrected priors is planned. CS-2b′ (2026-11-16, simulation, beam-splitter parameters ASSUMED): at equal data windows,
the passive read's error is 0.18-0.29x that of the best CNOT-based read; genuine parity misread 1.6e-4; correlated
multi-patch hooks 2.4e-4.

## 6. Planned work that decides value (not needed for a disclosure)
Stage 2 of cell 1 under the short-hop-noise calibration; U2 stage B (requirement curve in (eta_BS, theta), second
operating point) and stage C; U3 (the C-net / C-hub parity resource and the teleported read of one weight-4 check on the
framework, against a CNOT tree read; queued directly after U2); the composed CNOT-free read vs bare d=3; circuit-level passive fusion; larger distance.

## 7. Prior art known to us (to be extended by a professional search)
- Knill, teleportation-based (Knill) error correction (Nature 2005 / PRA) — syndrome via teleportation through verified
  encoded Bell pairs.
- Steane-type syndrome extraction with verified ancilla blocks.
- Glancy-Knill; Schmidt & van Loock — passive syndrome extraction for (higher) GKP codes using encoded Bell resources and
  homodyne measurements only.
- Chao & Reichardt (flag qubits); Prabhu & Reichardt (postselected / parallel cat preparation).
- Fukui et al., encoded-fusion / GKP cluster-state architectures on optical platforms (public content only, incl.
  arXiv:2610.32838).
- Rozpedek et al., analog-ranked all-photonic GKP repeaters (analog selection of encoded resources).
- Noh, Chamberland & Brandao; Bourassa et al.; Tzitrin et al. — GKP surface-code / passive photonic architectures.
Our 2026-11-14 literature review reported the end-to-end combination (passive Bell-coupled reads with CNOT-free,
fuse-and-use resources and analog selection on a time-multiplexed QRL) as "not found"; this is a search pointer, not a
novelty opinion.

Patent documents found in a preliminary scan (2026-11-15; details and query list in
ip/prior_art_scan_passive_bell_read_2026-11-15.md; claims read from Google Patents text, paraphrased, not verified in the
registers; not a legal opinion):
- WO2022159902A1 (PsiQuantum, prio 2021-01-25; PCT shown as ceased, national phases unknown): beam-splitter networks with
  homodyne detection on GKP qubits; reconfigurable fusion sites choosing single-qubit vs joint entangling homodyne
  measurements. Covers the passive BS + homodyne Bell / fusion physics on GKP qubits; does not recite a parity read of
  surface-code data, gate teleportation between patches, a resource schedule or delay-line coupling.
- US11599820B1 (Amazon, prio 2021-03-05, active): analog distance of the GKP shift to the decision boundary turned into
  confidence values for decoding (independent claims); BS GKP-Bell teleportation EC only in a dependent claim.
- US11645570B1 (Amazon, prio 2021-03-05, active): qunaught preparation with a three-level ancilla (no overlap).
- US11341428B2 (Xanadu, prio 2020-09-29, active): chips generating a Raussendorf lattice with BS or CZ, GBS/PNR hybrid
  resource states, homodyne binning decoder (partial overlap on hardware / resources; no parity read, teleportation or
  schedule).
- US12164891B2 (PsiQuantum, prio 2022-02-10, active; compiler / reduced idle volume): claims not read (truncated).
- Public QRL hardware context: arXiv:2506.11236 (Yoshikawa, Asavanant, ..., Furusawa, 2025-06-12), configuration design
  of multimode Gaussian operations on QRL cluster states.

## 8. Candidate distinguishing features (for the attorney to assess; not claims)
Updated after the preliminary patent scan: the passive BS + homodyne Bell / fusion measurement on GKP qubits as such
(WO2022159902A1) and analog-confidence decoding as such (US11599820B1) appear in existing filings, so neither is likely to
distinguish on its own. The candidates are the COMBINATIONS and the QRL-specific schedule:
1. Passive transfer of logical surface-code patches between coupled processors through a beam-splitter Bell pair (U2a),
   and the nonlocal CNOT built from that pair with local CNOTs only (U2b), replacing link-crossing transversal CNOTs
   (not recited in any claim read so far) — likely the most valuable candidates. U2a is now evaluated: ~0.4x the error
   of the CNOT route per transfer with demonstrated-class beam splitters, with synchronous generation and use (zero
   storage) as the condition that makes it work (section 5). U2b is valued for reach, not error.
2. Parity (stabilizer) reads of surface-code / outer-code data through passive Bell coupling at matched time bins between
   coupled time-multiplexed CV processors (U1 + hardware context).
3. CNOT-free preparation of the parity resource with a near-zero storage-row "fuse and use" schedule on delay-line
   hardware (cell 2: storage, not fusion noise, sets the limit).
4. Analog selection of resources and outcomes only in combination with 1-3.
5. The fully passive parity resource "C-net" (section 4): Bell pairs plus one passive network and homodynes on the partner
   modes, no fusion of delivered modes and no squeezing, with digital Pauli frames, applied transversally to surface-code
   patches; and the unbalanced (2/3) beam-splitter Bell measurement between rectangular- and square-lattice GKP modes.
   Not yet checked against the prior art. Caution: linear-optical preparation of GKP stabilizer / cluster states with
   static beam splitters and homodynes, without inline squeezing, is published in general form (Tzitrin et al., PRX
   Quantum 2, 040353 (2021); Walshe et al., PRL 134, 100602 (2025); abstracts only read by us), so C-net alone may not
   distinguish; the candidate is its use as the parity resource of a teleported surface-code check read (with 1-2).
6. Choice of the outer code for passive multi-check resources by the integer sign-lift condition (section 4): outer CSS
   codes whose checks admit signs with exactly orthogonal X and Z checks, with check weight <= 4, so that a sector- or
   code-level resource is prepared and measured with beam splitters and homodynes only. Not yet checked against the prior
   art (integer / chain-complex lifts of CSS codes appear in the GKP and homological-code literature in other roles).
5b. Extension of feature 5 (2026-11-16): passive CSS Clifford resources for gate teleportation between surface-code
   patches. The Choi state of any CNOT circuit (CSS) is prepared from beam-splitter Bell pairs and one passive partner
   network with homodynes (for a two-patch CNOT: 4 Bell pairs per mode position, partners measured in Z_aZ_c, Z_bZ_cZ_t,
   X_aX_cX_t, X_bX_t, 4 digital frame bits; CZ with a Fourier on the target), and the CNOT is applied by teleporting the
   data patches through it with homodyne Bell measurements. Data patches never undergo a physical two-mode gate across
   QPUs; resources are produced just in time in the time bins before use. Checked by stabilizer simulation on all
   branches (resource 16/16, teleport 256/256, random CNOT circuits 320/320) [derivation + simulation check; logical
   performance estimated, not yet measured]. Not yet checked against the prior art. Caution: teleportation-based fault
   tolerance (Knill, around 2005) and fusion-based quantum computing (Bartolucci et al., 2021) build gates from resource
   states and Bell-type measurements; the candidate is the passive, CSS-restricted construction of such resources for
   GKP surface-code patches on the QRL with digital frames and just-in-time time-multiplexed scheduling (with 5, 6).
5c. Extension (2026-11-16): selection of passive resources inside the time-multiplexed schedule without storage.
   (i) Rank selection of passively prepared multipartite resources (the C-net parity / Choi resources of 5 and 5b) on the
   soft confidence of their partner-measured frame bits, decided inside the mandatory projection window of the resource,
   so that discarding costs no storage of delivered modes; (ii) defer-on-reject: a rejected read resource turns the data's
   Bell-measurement bins into an ordinary error-correction round and the read moves to the next slot, with no switch on
   the data path; (iii) a compiler/scheduler rule that selection happens only within the classical slack of a mandatory
   resource window and never by inserting storage rows. Basis: derivation and a Gaussian shift-model check (10-80x fewer
   wrong frame bits at keep fraction 0.8; not our decoder; logical gain to be measured). Plain beam-splitter Bell pairs
   offer nothing to select on (derivation), so (i) applies to resources with a projection window. Not yet checked
   against the prior art. Caution: entanglement purification and post-selection of resources are well established
   (Bennett et al. 1996, Deutsch et al. 1996, Knill 2005, from memory, unchecked) and soft rank selection of verified
   GKP Bell resources is published (Fukui et al. 2018; Fukui et al. arXiv:2610.32838, Sec. IV.4, public text); the
   candidates are only the combinations (i)-(iii) with 5 / 5b on the QRL.
5d. Extension (2026-11-17): a magic-state distillation factory whose entire Clifford layer is passive. 15-to-1 (and
   8T-to-CCZ) are written in Pauli-product-measurement form (Litinski, arXiv:1905.06903): Z-type multi-patch parity
   measurements of weight 3-6 including the magic patch, plus single-patch readouts. Each parity measurement is a C-net
   passive teleported parity read (features 2, 5) with digital frames, instead of transversal CNOTs or lattice surgery.
   The conditional S of each T consumption uses an on-demand |Y> layout that fits 3 link ports per processor.
   Status: design and leading-order analysis, construction checked by a phase-polynomial test; no logical simulation yet
   (cells F-PPM / F-CB-C / F-2L-C / F-val planned). Not yet checked against the prior art. Caution: PPM-based distillation
   is published (Litinski 2019); the candidate is only its realisation with passive Bell-coupled reads on coupled QRL
   processors (with 2, 5, 5b, 5c).
5e. Extension (2026-11-17): a "SIMD" distillation factory on the logical qubits of one high-rate outer-code block
   (e.g. BB [[144,12,12]]): one transversal inter-block operation advances the same step of up to 12 factories at once.
   Status: idea only, blocked by addressable magic injection and per-logical conditional S (planned cell C3). Not yet
   checked against the prior art (fold-transversal / automorphism gates on qLDPC codes are published; the candidate is
   the parallel-factory use with passive reads).
5f. Supporting detail (2026-11-17), probably not a feature on its own: the decoder's per-shot analog priors for passive
   Bell readings must use the post-teleportation residual variance of the read mode, not the variance of the teleported
   (Knill) decision variable. With the latter, the decoder misplaces errors into the data patches. In simulation, this
   alone made about half (inner distance 3) to all resolvable (inner distance 5, small sample) of the passive read's
   apparent data damage. This affects every evidence number in section 5 measured before 2026-11-17 (pessimistic for
   the passive route). Listed so that the attorney knows the evidence is being re-measured; decoder modelling as such is
   standard.
5g. Extension (2026-11-17): one passively prepared multi-check resource per distillation round. All Z-type parity
   measurements of a 15-to-1 (or 8T-to-CCZ) round are done by ONE transversal teleport of every data and magic patch through
   the Choi state of the joint parity projector, prepared C-net style (Bell pairs, one passive partner network, homodynes,
   digital frames). The integer sign lift always exists because each parity measurement owns its magic patch
   ([-P | I] against [I | P^T]). The adaptive X/Y readouts of the magic patches all follow one decode. Effect at first order:
   the output patch's exposure to read damage drops from 7 reads to 1 (8T-to-CCZ: 12 to 3), and 11 time slots become 1.
   A grouped variant (three resources per round) bounds the partner-network weight. Status: derivation plus exact and
   stabilizer checks (sign rule, Choi state and frame affine 300/300 branches each; distillation term 35 / 28 and the same
   output state as the sequential form). Expected limitation: the X-type frame bits need weight-16 partner networks
   (weight 10 for CCZ), so at today's simulated rates the full resource is not expected to pay; the grouped form at
   weight 8 is the near-term candidate. Not yet checked against the prior art. Caution: teleportation-based error
   correction (Knill, around 2005, unchecked), fusion-based quantum computing (Bartolucci et al. 2021) and PPM-based
   distillation (Litinski 2019) are published; the candidate is the passive one-shot multi-check resource for a
   distillation round on coupled QRL processors (with 5, 5b, 5d).
Open for the IP team: claims of US12164891B2; national-phase status of WO2022159902; J-PlatPat (Japanese university /
NTT / own filings on the QRL); full-text Espacenet / Patentscope search.

## 9. Disclosure status and dates (from the internal records; JST)
- 2026-10-13 12:58: internal model of Knill-style (teleportation-based) outer syndrome extraction compared with
  Steane-style (moquren-emu commit 9a7ff3b6) — background, general textbook concept, internal only.
- 2026-11-14 ~23:20: the user proposes the HYBRID READ (cat/GHZ resource prepared offline among ancillas + flag
  verification + passive Bell-measurement coupling to the data) — plans/logical_layer/read_protocol_plan.md, "HYBRID READ".
- 2026-11-15 00:02: first passive Bell-measurement requirement cell built (bell4, commit 483af72d); hybrid read cells
  (commits 48c6e48e, 759ee926) during the night.
- 2026-11-15 (morning): mechanism M14 established (CNOT damage on the resource follows it into the data) -> CNOT-free
  variant (BS Bell pairs, passive GHZ fusion, fuse-and-use) — cnot_free_resource_SPEC.md; cell 2 zero-storage result
  (commit cc7c0c17); cell 1 stage 1 analysis (commit a3fb876e).
- 2026-11-15 ~18:00: use U2 (gate teleportation between surface patches through the passive BS Bell pair, replacing the
  transversal CNOT layer) proposed in the analysis of cell 1 and agreed by the user (docs/decisions.md, 2026-11-15).
- 2026-11-15 21:36: U2 stage A result (moquren-emu commit 312b531e); 22:16 the user judges the passive transfer worth
  using with the demonstrated-class beam splitter at zero storage (docs/decisions.md).
- 2026-11-15 ~23:28: the "C-net" fully passive construction of the parity resource and the unbalanced-splitter Bell
  measurement derived in the internal pre-flight review of the U3 study plan (plans/logical_layer/u3_passive_outer_read_SPEC.md,
  stabilizer-simulator check); the user decides to include it (~23:31).
- 2026-11-15 ~23:57: sign-lift check of the outer codes and the weight dependence of the C-net frame bits (internal
  scripts, no data files; docs/results.md); the user decides to include it (~23:58).
- Disclosure: internal only (local repositories, internal notes, the user's private Slack self-DM). No talk, preprint,
  paper or external message has described it. Paper v5 (internal, not submitted) keeps section V.D neutral with a
  "wording pending IP check" note; the teleported-read figure is internal only.
- 2026-11-16 12:50: passive CSS Clifford resources for gate teleportation (feature 5b): construction and stabilizer
  branch checks in an internal design note (plans/logical_layer/bb144_logical_ops_design.md, section 10); the user decides
  to include it (2026-11-16).
- 2026-11-16 13:10: selection of passive resources inside the projection window, defer-on-reject and the no-storage-rows
  scheduling rule (feature 5c), from an internal design note (plans/logical_layer/bb144_logical_ops_design.md, section
  11.6); the user decides to include them (2026-11-16).
- 2026-11-16 (pushed ~16:05, deleted 16:16): the moquren-emu branch gui-hw, whose history contains the internal passive-read /
  C-net / code-search work, was briefly pushed to the company's PRIVATE GitHub repository (4 collaborators besides the
  inventor). Branch deleted at 16:16; collaborators who fetched it in that window keep a copy. Not public. To be noted
  for the IP team.
- 2026-11-17 03:15: internal finding that the passive read's per-read data damage was largely a decoder-prior error (5f);
  internal notes plans/logical_layer/cs2b_data_damage_findings.md and _SPEC.md. Evidence in section 5 is marked for re-measurement.
- 2026-11-17 ~03:53: "SIMD" factory on BB-block logicals (5e) proposed in an internal design draft
  (plans/software/magic_factory_two_level_amendment_SPEC.md, section 1(d)).
- 2026-11-17 ~03:55: the user proposes using C-net instead of CNOTs for the magic factory (5d); addendum written 03:57
  (plans/software/magic_factory_cnet_arm_addendum_SPEC.md). The user decides at 04:01 that 5d and 5e go into this disclosure.
- 2026-11-17 04:03: derivation of C-net for magic states started (plans/logical_layer/cnet_magic_state_derivation.md).
- 2026-11-17 04:28-04:48: one-shot multi-check resource for a distillation round (5g) checked in an internal derivation (plans/logical_layer/cnet_multicheck_resource_check.md); the user decided at ~04:27 to include it if it holds (verdict: feasible with conditions).
- Related earlier IP memo: ip/ip_memo_unit_leader.md (themes P1-P3); this disclosure is a possible new theme (P4).

## 10. Inventors and contributions (to be confirmed by the user and decided by the IP team)
- Emmanuel Lembe (OptQC): conceived the hybrid read (offline resource + verification + passive Bell coupling to the
  data, 2026-11-14), set its constraints (no squeezing beyond 22 dB, patch-level resources), directed the study and the
  CNOT-free direction, and agreed the gate-teleportation use (U2).
- Other contributors: none known to the drafter; the user to add any colleague who contributed to the conception
  (e.g. discussions with the unit leader or the architecture / hardware teams).
- Supporting internal documents: plans/logical_layer/mechanism_map.md (M10, M14 + addenda), hybrid_read_SPEC.md,
  cnot_free_resource_SPEC.md, read_protocol_plan.md ("HYBRID READ"), docs/results.md entries of 2026-11-15,
  docs/decisions.md 2026-11-15, literature/perplexity/2026-11-14_hybrid_cat_flag_bell/, ip/prior_art_scan_passive_bell_read_2026-11-15.md.
