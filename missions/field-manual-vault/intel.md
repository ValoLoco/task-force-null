---
type: mission-intel
tags: [mission, field-manual-vault, military-publications, reference]
status: current
updated: 2026-12-02
source: "https://www.trex-arms.com/field-manual-vault/download"
---

# Mission Intel: T-REX Arms Field Manual Vault

## Objective
Ingest and index the T-REX Arms Field Manual Vault (Markdown-only distribution, 787 MB) as a searchable reference corpus for TFN operators. Enable operators to query military doctrine, technical manuals, and training publications on demand.

## Source
- **Website**: https://www.trex-arms.com/field-manual-vault/download
- **Distribution**: BitTorrent (Markdown files: 787 MB direct download)
- **Index**: `index.csv` (4.8 MB, 6,472 rows, one per publication)
- **Integrity**: `SHA256SUMS` (18 KB)
- **Release**: 2026-11

## Vault Structure

| Family | Publications | Description |
|--------|-------------|-------------|
| Doctrine & Field Manuals | 3,178 | ADP, FM, ATP, MCWP, JP, etc. — how units fight/operate |
| Technical & Equipment Manuals | 1,161 | TM, NAVSEA, NAVFAC, MIL-STD — maintain/run gear |
| Histories & Studies | 997 | CMH, CSI, CALL, PROVN — lessons learned, historical |
| Standards, Tests & Policy | 608 | AR, DA PAM, MIL-STD, UFC — policy, standards, specs |
| Training & Courses | 412 | TC, STP, ARTEP, NAVEDTRA — how to train tasks |
| Declassified & Intelligence | 116 | CIA, OSS, SOA — historic intel, special ops |

## By Service Branch
- **Army**: 5,529
- **Joint**: 436
- **Marine Corps**: 320
- **Navy**: 147
- **Air Force**: 40

## Key Publication Types (Top 15)
| Type | Count | Purpose |
|------|-------|---------|
| FM / MCWP | 2,048 | Field manuals — how units fight |
| TM | 1,074 | Technical manuals — maintain gear |
| ATP / MCRP / MCTP | 220 | Techniques & reference |
| CMH | 524 | Center of Military History studies |
| CSI | 306 | Combat Studies Institute |
| TC | 144 | Training circulars |
| JP | 153 | Joint publications |
| MIL-STD / MIL-HDBK | 62 / 36 | Military standards/handbooks |
| AR | 112 | Army regulations |
| ADP / ADRP / MCDP | 19 / 16 / 17 | Doctrine principles |
| DA PAM / PAM | 39 / 7 | Dept of Army pamphlets |
| CALL | 71 | Center for Army Lessons Learned |
| MCO | 1 | Marine Corps orders |
| NAVEDTRA | 114 | Navy training |
| TOP | 236 | Test operating procedures |

## Access Strategy (MD-only, 787 MB)
1. **Index-first**: Use `index.csv` to search/filter publications by branch, type, family, keyword
2. **On-demand download**: Each topic is a separate zip; download only needed topics
3. **Topic zips** (examples):
   - `MD/Doctrine & Field Manuals/Comms & Signal.zip`
   - `MD/Technical & Equipment Manuals/Comms & Signal.zip`
   - `MD/Training & Courses/TC.zip`
   - `MD/Histories & Studies/CMH.zip`

## Download URLs
- **Markdown index**: https://files.trex-arms.com/vault/2026-11/index.csv
- **SHA256SUMS**: https://files.trex-arms.com/vault/2026-11/SHA256SUMS
- **Markdown zips**: `https://files.trex-arms.com/vault/2026-11/MD/<Family>/<Topic>.zip`

## Risks
| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| 787 MB storage | high | medium | Download selectively; clean after use |
| BitTorrent blocked | medium | low | Direct HTTP download available for zips |
| Stale release (2026-11) | low | low | Check for newer release annually |
| Copyright (public domain) | none | none | All US Gov works = public domain |

## Decisions
| Decision | Rationale | Status |
|----------|-----------|--------|
| MD-only (not PDF/EPUB) | Smallest viable (787 MB vs 108 GB); text searchable | done |
| Mission folder in `missions/field-manual-vault/` | Consistent with other missions; not in armory/brain | done |
| Use index.csv as primary catalog | 4.8 MB, 6,472 rows, full metadata | done |
| No bulk download yet | Select topics per operator need | pending |

## Open Questions
- Which topics should be downloaded first for current mission needs?
- Should we build a local search index (SQLite/FTS) over the markdown corpus?
- Do operators need a `tfn armory search` extension for this corpus?

## Next Actions
1. Create `board.md` with topic-specific tasks for each operator role
2. Build a lightweight search script over `index.csv`
3. Download priority topics on demand (e.g., Comms & Signal, Medical, Engineering)