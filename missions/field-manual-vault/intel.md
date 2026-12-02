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

## Access Strategy (MD-only, 787 MB via BitTorrent)
1. **Download via BitTorrent** (required - no direct HTTP):
   - Torrent: `FieldManualVault_2026-11.torrent` (~108 GB full, includes MD/ folder)
   - Or: `field-manual-vault_eng_2026-11.zim.torrent` (21.8 GB Kiwix/ZIM)
   - Magnet links on: https://www.trex-arms.com/field-manual-vault/download
2. **Selective extraction**: In your torrent client, uncheck PDF/ and EPUB/ folders, keep only MD/
3. **Point to local path**: Set `VAULT_MD_DIR` in `squad.env` to extracted MD folder
4. **Search locally**: Use `scripts/vault-search.py` (searches index.csv) + grep on extracted MD files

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
| No bulk download yet | Select topics per operator need | done - downloaded via BitTorrent |
| Local MD corpus at `missions/field-manual-vault/md/` | 6,472 files extracted, 2.4 GB | done |

## Open Questions
- Should we build a SQLite FTS search index over the extracted MD corpus?
- Do operators need a `tfn armory search` extension for this corpus?
- Which topics should be prioritized for current mission needs?

## Next Actions
1. Build SQLite FTS search over extracted MD files (`tfn vault search <query>`)
2. Download priority topics on demand (already done - full MD corpus present)
3. Integrate into TOC dashboard as reference source