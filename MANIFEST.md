# IP folder MANIFEST (stage 1: LIST ONLY, nothing moved yet)

CONFIDENTIAL / IP, internal (company only). Written 2026-12-21 22:56 JST by the Fable mechanism-map agent. Search: find + grep over CLAUDE.md, docs/, plans/ (literature, paper, operations, logical_layer), ip/, scratchpad/ for IP / invention / disclosure / filing / patent / claim inventory / prior art / exposure audit names.

NOTE FOR THE USER: a folder `/home/varda/emulator/ip/` (lower case, NOT under git) already holds the IP documents. The order names a dedicated folder `IP/` with its own git repo; `ip/` and `IP/` differ only by case (clash on Windows / Drive copies). Planned: move the files of `ip/` into `IP/<topic>/`, leave pointer stubs in `ip/`.

## A. To move (IP documents proper)
| old path | title | file date | sha256 (12) | covers | planned new path |
|---|---|---|---|---|---|
| ip/invention_disclosure_passive_bell_read_DRAFT_2026-11-15.md | Invention disclosure (DRAFT): passive Bell-coupled parity reads and gate teleportation | 2026-11-19 | d7d761838035 | C-net / passive read / gate teleportation / factory layer features | IP/disclosure/ |
| ip/claim_inventory_DRAFT_2026-11-19.md | Claim inventory (DRAFT) | 2026-11-19 | 82a43e3213c2 | technical claim elements for counsel | IP/claims/ |
| ip/prior_art_scan_passive_bell_read_2026-11-15.md | Preliminary patent prior-art scan | 2026-11-15 | 2ae1cb8c70c6 | prior art for the passive read | IP/prior_art/ |
| ip/exposure_audit_2026-11-19.md | Exposure audit | 2026-11-19 | 8394c7f3b36d | what left the machine / team | IP/audits/ |
| ip/ip_passage_audit.md | IP passage audit of the logical-layer paper (2026-10-20) | 2026-10-20 | 1c0fb8153536 | paper passages: know-how vs claim elements | IP/audits/ |
| ip/ip_memo_unit_leader.md | IP memo for the unit leader (EN/JP), SUPERSEDED annotation | 2026-11-19 | e6b42b96e486 | memo (numbers void per its own annotation) | IP/memos/ |
| ip/ip_memo_unit_leader_v1.md | IP memo for the unit leader v1, SUPERSEDED annotation | 2026-11-19 | 3d07b196c393 | memo v1 (numbers withdrawn per its own annotation) | IP/memos/ |

## B. Needs the user (ambiguous: NOT moved)
| path | why ambiguous |
|---|---|
| plans/paper/ip_passage_audit.md (3fded527af24) | newer rewrite (2026-10-27, paper v4) of the passage audit; lives in the plans git repo and belongs to the paper track |
| scratchpad/mm_v4_neon/ip_claim_inventory_draft_2026_11_29.md (7789d333d986) | Neon-origin claim inventory draft (DATA, not re-checked); copies in scratchpad/neon_handoff_20*/; scratchpad is not a document home |
| plans/logical_layer/cnet_overview.md and the C-net / passive-read / BB144 / factory design records under plans/logical_layer, plans/operations | IP CONTENT but working design and run records cited by many other records: treated as technical records, not IP documents |
| docs/ sections on IP (established_results U25, decisions) | registry text, not documents |

## C. Not IP documents (name match only; not moved)
- plans/logical_layer/cluster_flags_AB_G2_prereg_addendum4b/4c_disclosure_2026-11-20.md (pre-registration disclosures of deviations)
- plans/logical_layer/md_audit_inventory_2026-11-19/F3_theory_paper_literature_ip_review.txt (file inventory)
- scratchpad/ofc4_build/ip_try.py (integer programming script)

## D. References to the old paths (to be reported, not edited)
14 files cite an ip/ path (list added at the move).

## E. Moves executed 2026-12-21_2305 (files only; sha256 identical before and after)
| old path | new path | sha256 (12) |
|---|---|---|
| ip/invention_disclosure_passive_bell_read_DRAFT_2026-11-15.md | IP/disclosure/invention_disclosure_passive_bell_read_DRAFT_2026-11-15.md | d7d761838035 |
| ip/claim_inventory_DRAFT_2026-11-19.md | IP/claims/claim_inventory_DRAFT_2026-11-19.md | 82a43e3213c2 |
| ip/prior_art_scan_passive_bell_read_2026-11-15.md | IP/prior_art/prior_art_scan_passive_bell_read_2026-11-15.md | 2ae1cb8c70c6 |
| ip/exposure_audit_2026-11-19.md | IP/audits/exposure_audit_2026-11-19.md | 8394c7f3b36d |
| ip/ip_passage_audit.md | IP/audits/ip_passage_audit.md | 1c0fb8153536 |
| ip/ip_memo_unit_leader.md | IP/memos/ip_memo_unit_leader.md | e6b42b96e486 |
| ip/ip_memo_unit_leader_v1.md | IP/memos/ip_memo_unit_leader_v1.md | 3d07b196c393 |

Pointer stubs left at each old path: `ip/<name>.md.moved_to_IP.txt`. Counts: moved 7; not moved (needs the user) 4 groups (section B); not IP documents 3 (section C).

## F. Files that still cite an old ip/ path (reported, NOT edited)
- docs/decisions.md
- docs/established_results.md
- plans/operations/server_runbook_and_migration_2026-11-20.md
- plans/operations/server_policy_proposal_2026-11-19.md
- plans/operations/neon_h29_package/item4_squeezing_floor/established_rows_item4.md
- plans/logical_layer/project_audit_fable_2026-11-19_annexes.md
- plans/logical_layer/md_audit_F3_fable_2026-11-19.md
- plans/logical_layer/cnet_overview.md
- plans/logical_layer/established_results_snapshot_2026-11-19.md
- plans/logical_layer/project_audit_fable_2026-11-19.md
- plans/logical_layer/u3_passive_outer_read_SPEC.md
- plans/paper/ip_passage_audit.md
- plans/paper/mechanism_paper_safe_2026-11-19.md
- plans/software/m3_bs_u2_SPEC.md

## G. Old ip/ folder removed (2026-12-21 23:22 JST, user decision 2026-12-21 23:09)
Verification: ip/ held only the 7 pointer stubs; each of the 7 moved originals has an identical-sha copy in IP/ (d7d761838035, 82a43e3213c2, 2ae1cb8c70c6, 8394c7f3b36d, 1c0fb8153536, e6b42b96e486, 3d07b196c393: all yes); no unique file. ip/ was not under git: backup scratchpad/ip_old_backup_20261221_232252.tar.zst (8 entries, zstd -t OK), then removed.
Repointed (mechanical path replacement): the 14 files of section F (docs/ files backed up as *.bak_2026-12-21_2323, dated annotation added; 11 plans files committed in plans 19af266f with --only; plans/operations/neon_h29_package/item4_squeezing_floor/established_rows_item4.md edited in the working copy but NOT committed: it is an uncommitted intent-to-add entry of someone else). Not edited: decisions.md line 880 (a category list, not a path) and the 2026-12-21 decision line itself; CLAUDE.md cites no ip/ path. Remaining citations outside the 14: WORKSPACE.md, plans/logical_layer/md_audit_inventory_2026-11-19/F3_theory_paper_literature_ip_review.txt (file inventory), and the dated originals inside IP/.
