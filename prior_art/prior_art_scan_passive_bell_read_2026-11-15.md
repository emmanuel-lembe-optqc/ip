# Preliminary patent prior-art scan: passive Bell-coupled parity reads (DRAFT, 2026-11-15)

CONFIDENTIAL. Internal starting list for the IP team. NOT a legal opinion; no patentability or freedom-to-operate judgement.
Source idea: ip/invention_disclosure_passive_bell_read_DRAFT_2026-11-15.md (sections 3, 4, 8). Every query was generic and
per element (list in section 4). Claim text could NOT be read for any entry (the fetch tool returned descriptions/abstracts,
truncated before the claims); all "claim summaries" below are from abstract/description and must be checked against the
granted claims. Status/dates are as shown by Google Patents (which labels status as an assumption). Search depth is thin:
one search tool, no direct Espacenet/Patentscope/USPTO full-text queries.

Element key: U1 = parity read via passive Bell coupling; U2 = gate teleportation between surface patches; CF = CNOT-free /
fuse-and-use resources with near-zero storage on delay lines; AN = analog selection / soft decoding; TM = time-multiplexed CV hardware.

## 1. Table

| # | Number | Title | Assignee | Priority / publication / status | What it appears to cover (description/abstract, claims NOT read) | Elements | Rating |
|---|---|---|---|---|---|---|---|
| 1 | US11599820B1 https://patents.google.com/patent/US11599820 | Fault-tolerant quantum error correction with a surface GKP code | Amazon Technologies | prio 2021-03-05; granted 2023-03-07; "Active" (Google) | Surface code of GKP qubits; decoding by minimum-weight matching with edge weights from analog position/momentum confidence values; description also covers teleportation-based GKP correction with two ancilla GKP states, beam splitter, homodyne readout. | U1 (partly: GKP teleportation via beam splitter + homodyne), AN | close |
| 2 | US11645570B1 https://patents.google.com/patent/US11645570 | Preparation of qunaught states for a surface GKP code using a three-level ancilla system | Amazon Technologies | prio 2021-03-05; granted 2023-05-09; "Active" | Qunaught (ancilla) state preparation for the surface GKP code; description repeats teleportation-based correction and analog-weighted matching. Claims likely on state preparation (unverified). | U1 (description), AN | partial |
| 3 | WO2022159902A1 https://patents.google.com/patent/WO2022159902A1/en | Generation and measurement of entangled systems of photonic GKP qubits | PsiQuantum | prio 2021-01-25; published 2022-07-28; shown as "Ceased" for the PCT (national phases not checked) | Beam-splitter network plus homodyne readout giving entangling projective measurements on GKP qubits (n-GHZ, joint XX/ZZ Bell-type); fusion-based computing with reconfigurable fusion sites and a decoder using the outcomes. | U1, CF (GHZ-type fusion), partly U2 | close |
| 4 | US11543731B1 https://patents.google.com/patent/US11543731 | Generation of entangled photonic states | PsiQuantum | prio 2018-11-21; granted 2023-01-03; "Active" | Generating m-photon entangled states by detection, with a second detection to check the target state; fusing resource states into larger entangled states (family incl. US11126062, US11947242, not checked). | CF (GHZ/resource generation, photon-based) | background |
| 5 | US11475347B1 https://patents.google.com/patent/US11475347 | Systems and methods for generating entanglement between qubits | PsiQuantum | prio 2018-11-21; granted 2022-10-18; "Active" | Multiplexed generation of non-qubit photonic resource states ("primates") fused into GHZ states. | CF | background |
| 6 | CA3143227A1 https://patents.google.com/patent/CA3143227A1/en (family also JP7571955B2 https://patents.google.com/patent/JP7571955B2/en) | Photonic quantum computer architecture | PsiQuantum | prio 2019-06-21; published 2020-12-24; pending (CA) | Resource-state generator per clock cycle; fusions between states from different cycles using delay lines ("interleaving"); one generator for large structures. | CF (delay-line schedule, discrete-variable), TM (generic) | partial |
| 7 | AU2022272255A1 https://patents.google.com/patent/AU2022272255A1/en | Interleaving module for fault-tolerant quantum computer | PsiQuantum | prio 2021-01-29; published 2023-08-17; pending | Interleaving modules: reconfigurable fusion circuits, routing paths, delay lines and switches selecting qubit paths from resource states. | CF (delay-line fuse schedule), U2 (lattice-surgery as selective boundary fusion) | partial |
| 8 | US12164891B2 https://patents.google.com/patent/US12164891 | Compiler systems and methods for quantum computer with reduced idle volume | PsiQuantum | prio 2022-02-10; granted 2024-12-10; "Active" | Surface-code patches in qubit modules; quickswap connections moving logical qubits between modules; port connections for joint measurements between patches within one code cycle. | U2 (module-to-module patch operations), CF (idle volume) | partial |
| 9 | US12488268B1 https://patents.google.com/patent/US12488268B1/en | Resource efficient logical quantum gates | PsiQuantum | prio 2021-10-26; granted 2025-12-02; "Active" | Encoded S gate in surface code via port and ancillary portions, domain wall; context of fusion-based architecture. | U2 (logical gate in surface code, not via Bell pair) | background |
| 10 | US11341428B2 https://patents.google.com/patent/US11341428 | Scalable photonic quantum computing with hybrid resource states | Xanadu Quantum Technologies | prio 2020-09-29; granted 2022-05-24; "Active" | GKP/squeezed hybrid resource states, delay-line 1D cluster states stitched into 2D/3D cluster states stored in delay lines, with feed-forward measurement. | TM, CF (resource states on delay lines), partial AN | partial |
| 11 | US12688448 (Google: US12688448B2) https://patents.google.com/patent/US12688448B2/en | Measurement based photonic quantum computing system | Technical University of Denmark | prio 2021-01-08; granted 2026-07-21 (as shown); "Active" | Entangled optical pairs with relative time delay; delocalised measurement architecture with beam splitter, variable couplers, delay units and homodyne detectors for gates by projective measurement. | TM, U2 (gate by measurement, CV) | partial |
| 12 | US20230318716A1 (grant US12457043B2) https://patents.google.com/patent/US20230318716A1/en | Optical apparatus for quantum computing, system, method and storage medium | Tencent Technology (Shenzhen) | prio 2021-10-27; published 2023-10-05; grant 2025-10-28 | Fibre loops of different lengths giving photons different delays in a cluster state; feed-forward method. | TM | partial |
| 13 | US9083473B1 https://patents.google.com/patent/US9083473B1/en | Two dimensional photonic cluster state generator from sequential photons with fixed delay loopback | US Air Force | prio 2013-09-19; published 2015-07-14; "Active" | Chip with delay lines/interferometers, entangling gate and fixed delay loopback to entangle photons in 2D. Sibling US9077457B1 (variable delay loopback), not opened. | TM (single-photon, not CV) | background |
| 14 | WO2016168920A1 https://patents.google.com/patent/WO2016168920A1/en | Method and system for the generation of optical multipartite quantum states | not read (unverified) | not read | Generation of CV cluster states by four-wave mixing (from search snippet only). | TM | background |
| 15 | US12717559 (number from search result only; Google page returned 404) https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12717559 | "Quantum computer with selectable coupling between logical qubits" (title from search listing) | NOT VERIFIED | not verified | Content could not be fetched; title suggests coupling between logical qubits, possibly relevant to U2. | U2 (unverified) | unverified: check |

Not found as patents (only papers): Knill teleportation error correction; Steane-type extraction; time-domain-multiplexed CV cluster states
in the university groups' domain (no relevant patent surfaced, but the search tool is weak for this; a manual assignee search is advised).

## 2. Closest documents (neutral reading; claims not read)

**WO2022159902A1 (PsiQuantum).** From the description, it appears to cover measuring several GKP qubits through a beam-splitter network followed by homodyne detection, including a two-qubit Bell-type measurement (joint XX and ZZ) and n-GHZ-type measurements, inside a fusion-based architecture with reconfigurable fusion sites and a decoder. It does not appear to address time-multiplexed coupled CV processors with matched time bins, parity reads of surface-code patches as an outer-code read, a near-zero-storage "fuse and use" schedule, or an explicit comparison against CNOT-made resources. The PCT is shown as ceased; national/regional phases were not checked.

**US11599820B1 (Amazon).** It appears to combine a surface code over GKP qubits with matching edge weights set from analog homodyne-derived confidence values, and to describe teleportation-based GKP correction using beam splitters and homodyne readout without online squeezing. It does not appear to cover Bell coupling between separate surface patches for parity reads or gate teleportation, nor CNOT-free resource preparation on delay lines. The analog-weighting element (AN) overlaps with our feature 4 in generic form.

**US11645570B1 (Amazon).** Same family context (same priority). The description appears to repeat the teleportation-based correction and analog decoding, while the apparent subject is preparing qunaught ancilla states. Likely less close than US11599820 on the claims, but it should be read together with it.

**US11341428B2 (Xanadu).** It appears to cover hybrid GKP/squeezed resource states, delay-line generation of cluster states and stitching into higher-dimensional cluster states with feed-forward. It does not appear to cover Bell-coupled parity reads between processors, gate teleportation between surface patches, or the storage-row schedule. Closest on the hardware (TM) side.

**PsiQuantum interleaving/architecture family (CA3143227A1, AU2022272255A1, US12164891B2).** These appear to cover fusion networks with delay lines, and module-to-module patch operations and joint measurements, mainly for discrete-variable photons. They touch the "delay-line schedule of resources" and "inter-module patch operations" ideas generically but not the CV beam-splitter Bell coupling with analog values.

## 3. Gaps and limits

- Claims were not readable for any entry (page text truncated before claims); no claim-level comparison done. Priority/status are from Google Patents and are unverified against the registers.
- No result at all for: CV time-domain-multiplexed cluster-state hardware patents from the university/telecom groups; Knill/Steane teleportation-based EC patents; "gate teleportation between surface patches via Bell pair" in photonic CV; patents on analog post-selection of encoded resources (repeater context).
- Not accessed: Espacenet, WIPO Patentscope, USPTO Patent Public Search, JPO J-PlatPat, CNIPA (no direct query interface through the tools; only Google Patents pages and one Justia page, which returned 403 on fetch). Justia 11341428 listing was seen only in search snippets.
- US12717559 and the PsiQuantum family members US11126062 / US11947242 / US9077457 were not opened. US7003204 etc. were irrelevant hits.
- Fetch tool summaries come from a small model; numbers/dates should be rechecked on the primary pages.
- Recommended follow-up for the IP team: professional search by CPC (G06N10/40, G06N10/70, H04B10/70, G02F3/00 area), assignee/inventor sweeps for the main photonic companies (Xanadu, PsiQuantum, Amazon, Tencent, Japanese universities and telecom labs), and full claim reading of entries 1, 3, 10.

## 4. Exact queries used (WebSearch, "standard" mode; WebFetch used only on public patent URLs listed above)

1. teleportation-based error correction GKP qubit patent beam splitter homodyne syndrome extraction
2. fusion-based quantum computing GHZ resource state patent photonic
3. time-multiplexed optical cluster state delay line continuous-variable quantum computer patent
4. analog information decoding GKP homodyne soft decoding surface code patent
5. surface code logical gate teleportation Bell pair photonic patent
6. Xanadu patent GKP state error correction photonic quantum computer architecture time-domain multiplexed
7. patent quantum error correction Gottesman-Kitaev-Preskill teleportation Bell state beam splitter ancilla homodyne measurement logical qubit
8. patent continuous-variable cluster state quantum computing optical loop delay line two-dimensional measurement-based quantum computation
9. patent photonic quantum computing GKP qubit fault tolerant architecture entangled resource states measurement fusion
10. patent Knill error correction teleportation Bell measurement syndrome encoded Bell pair
11. continuous-variable quantum computing time-domain multiplexed cluster state delay line entanglement patent (domain: patents.google.com)
12. GKP state quantum error correction beam splitter homodyne photonic (domain: patents.google.com)
13. fusion resource state linking photonic fault-tolerant quantum computer logical qubit Bell measurement teleportation (domain: patents.google.com)
14. optical quantum computer cluster state generation loop delay squeezed light patent (domains: patents.google.com, patents.justia.com)
15. quantum computer lattice surgery photonic modules joint measurement logical qubits patent Bell pair resource state storage delay (domains: patents.google.com, patents.justia.com)

Query hygiene: no company/product/project/person names of ours, no numbers, no disclosure text. Third-party company names
(Xanadu, PsiQuantum) appear in query 6 only as assignees. Note: the search engine itself returned a paper titled with the term
"quad-rail lattice" (arXiv 2506.11236, public, other authors/our field's public term) in results for query 3, which I did not
query for; this term was never typed by me.

## Claims check of the closest documents (2026-11-15; Google Patents text, paraphrased; NOT a legal opinion)
E1 passive BS Bell / homodyne parity read of encoded data against a resource; E2 gate teleportation between patches via a
BS Bell pair; E3 CNOT-free resource with near-zero-storage schedule on delay lines; E4 analog values for selection /
soft decoding; E5 time-multiplexed CV hardware with coupled modules at matched bins.

| Document | Independent claims (gist) | E1 | E2 | E3 | E4 | E5 |
|---|---|---|---|---|---|---|
| WO2022159902A1 (PsiQuantum; prio 2021-01-25; PCT shown "ceased") | BS network + homodyne circuits on GKP qubits (cl. 1, 14); reconfigurable homodyne fusion sites choosing single-qubit vs joint entangling homodyne (cl. 22, 31) | partly (passive BS + homodyne Bell/fusion on GKP qubits; no stabilizer read of surface-code data) | no | no (fiber storage in dep. 30) | no | no |
| US11599820B1 (Amazon; prio 2021-03-05; active) | per-qubit GKP shift + analog distance to decision boundary -> confidence values for decoding (cl. 1, 6, 18) | no (dep. 16: BS GKP-Bell teleportation EC) | no | no | YES (analog confidence for decoding) | no |
| US11645570B1 (Amazon; prio 2021-03-05; active) | qunaught preparation with a three-level ancilla, displacement maintained under decay | no | no | no | no | no |
| US11341428B2 (Xanadu; prio 2020-09-29; active) | chip with sources + CZ or BS generating a Raussendorf lattice (cl. 1, 9); GBS/PNR hybrid resource states + multiplexer (cl. 5); homodyne-vector binning decoder (cl. 13) | partly (BS + homodyne lattice generation) | no | partly (BS-only entangling; heralded resources; no schedule) | partly (hard decoding from analog vector) | partly (sequential emission) |
| US12164891B2 (PsiQuantum; prio 2022-02-10; active) | claims NOT READ (text truncated; mirrors 403) | ? | ? | ? | ? | ? |
| arXiv 2506.11236 (Yoshikawa, Asavanant, ..., Furusawa; 2025-06-12) | public QRL paper: configuration design of multimode Gaussian operations on QRL cluster states (not a patent; hardware-side public context) | - | - | - | - | context |

Reading (neutral, for the IP team): no independent claim read here recites a stabilizer/parity read of surface-code data
through a passive Bell measurement (E1 as a whole), gate teleportation between patches (E2), or a CNOT-free
fuse-and-use resource schedule on coupled delay-line modules (E3+E5). Analog-confidence decoding (E4) is claimed by
US11599820B1 -> E4 alone is unlikely to distinguish; passive BS + homodyne Bell/fusion on GKP qubits is in WO2022159902A1
(PCT ceased; national phases unknown) -> E1-type physics is not new by itself. Open: US12164891B2 claims; national-phase
status of WO2022159902; J-PlatPat; Espacenet / Patentscope full-text search; Japanese university / NTT filings on QRL.
