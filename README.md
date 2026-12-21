# IP: the IP documents (CONFIDENTIAL / IP, internal, company only; never push)
Own git repository. Layout by topic: disclosure/, claims/, prior_art/, audits/, memos/; common/ (preamble, notation,
figure style and the two read figures copied from the mechanism repo at v7.0 (unchanged in v7.1)); pdf/ (builds).
For each document: `<name>.md` = the original as moved on 2026-12-21 (unmodified, first commit);
`<name>.tex` = the TeX edition (source of truth from now on): Part I alignment with mechanism map v7.0 and the
document's change log (`<name>_changes.tex`), Part II the original text (`<name>_original.tex`, content unchanged).
Build: `make` (latexmk -pdf). MANIFEST.md: what was moved, what was not, and who still cites the old paths.
