# IP documents: TeX sources are the source of truth; PDFs are builds (build/, copies in pdf/).
DOCS = disclosure/invention_disclosure_passive_bell_read_DRAFT_2026-11-15 claims/claim_inventory_DRAFT_2026-11-19 \
 prior_art/prior_art_scan_passive_bell_read_2026-11-15 audits/exposure_audit_2026-11-19 audits/ip_passage_audit \
 memos/ip_memo_unit_leader memos/ip_memo_unit_leader_v1
all:
	mkdir -p build pdf
	for d in $(DOCS); do TEXINPUTS=common:.: BIBINPUTS=common: latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build $$d.tex >/dev/null || { echo FAILED $$d; exit 1; }; cp build/`basename $$d`.pdf pdf/; done
.PHONY: all
