# Mission Board: field-manual-vault

## Objective
Build searchable reference corpus from T-REX Arms Field Manual Vault (MD-only, 787 MB) for TFN operators.

## Task Template

| ID | Title | Owner | Status | Acceptance |
|----|-------|-------|--------|------------|
| T-1 | Recon: Download Vault via BitTorrent (select MD only) | recon | done | MD folder extracted locally (~787 MB, 6,472 files) |
| T-2 | Recon: Verify SHA256SUMS against extracted files | recon | done | index.csv: OK |
| T-3 | Build: Local search API (SQLite FTS over extracted MD) | builder | todo | `tfn vault search <query>` returns relevant publications |
| T-4 | Build: Index.csv search + grep integration | builder | done | `scripts/vault-search.py` works with local MD files |
| T-5 | QA: Verify markdown content extraction quality | medic-qa | todo | Sample publications parse cleanly |
| T-6 | QA: Integrity check against SHA256SUMS | medic-qa | done | All downloaded files match checksums |
| T-7 | Docs: Operator quick-reference guide | comms | todo | One-pager: how to search, cite sources |
| T-8 | Deploy: Add to TOC dashboard as reference source | lead | todo | Visible in `tfn toc --web` under References |

## Gates

| Gate | Criteria | Verifier |
|------|----------|----------|
| recon-complete | Search index works; priority topics identified | lead |
| build-done | Search API + downloader functional | medic-qa |
| qa-pass | Content verified; checksums match | medic-qa |
| deploy-ready | Integrated into TOC; quick-ref published | command |

## Priority Topics by Operator Role

### Recon — Intelligence & Doctrine
- `Declassified & Intelligence/CIA` (96 pubs)
- `Declassified & Intelligence/OSS` (11 pubs)
- `Declassified & Intelligence/SOA` (9 pubs)
- `Doctrine & Field Manuals/Doctrine & Philosophy` (ADP, ADRP, MCDP, JP)

### Builder — Technical & Equipment
- `Technical & Equipment Manuals/Comms & Signal` (MIL-STD, TM for radio/signal)
- `Technical & Equipment Manuals/Engineering` (construction, utilities)
- `Technical & Equipment Manuals/CBRN` (chemical, biological, radiological, nuclear)
- `Technical & Equipment Manuals/Fires` (artillery, mortars, targeting)

### Medic-QA — Medical & Survival
- `Technical & Equipment Manuals/Medical` (TB MED, field sanitation)
- `Doctrine & Field Manuals/Fieldcraft & Survival` (survival, evasion, resistance)
- `Training & Courses/TC` (medical training circulars)

### Comms — Communications & Signal
- `Doctrine & Field Manuals/Comms & Signal` (ATP 6-xx, FM 6-xx, MCRP 6-xx)
- `Technical & Equipment Manuals/Comms & Signal` (TM for radio/crypto/satcom)
- `Joint/JP` (JP 6-xx joint comms)

### Lead — Standards, Policy, Training
- `Standards, Tests & Policy` (AR, DA PAM, MIL-STD, UFC)
- `Training & Courses/TC` (training circulars, STP, ARTEP)
- `Histories & Studies/CMH` (lessons learned, after-action reports)

### Command — Strategic Doctrine
- `Doctrine & Field Manuals/Doctrine & Philosophy` (ADP/AFDP/MCDP/JP 1, 3-0)
- `Joint/JP` (joint operations, planning, command & control)
- `Histories & Studies/CALL` (lessons learned)

## Squad Environment
Copy `squad.env.tmpl` to `squad.env` and fill in model bindings.

## Notes
- Total corpus: 6,472 publications across 6 families
- Index: `index.csv` (4.8 MB) — primary search catalog
- Integrity: `SHA256SUMS` — verify all downloads
- Download on demand: each topic = separate zip (~10-50 MB each)
- All content: US Government public domain (no copyright restrictions)