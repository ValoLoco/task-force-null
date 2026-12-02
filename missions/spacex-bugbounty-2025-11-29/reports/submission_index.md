# SpaceX/Starlink Bug Bounty -- Submission Index
**Mission ID:** spacex-bugbounty-2025-11-29
**Comms Operator:** tfn-comms (Task Force Null)
**Reporting Channels:**
- Web/Network: Bugcrowd platform (https://bugcrowd.com/engagements/spacex)
- Hardware/Satellite: vulnerabilityreporting@spacex.com (GPG encrypted)
**GPG Key:** https://starlink.com/.well-known/publickey.txt
**Policy Reference:** https://bugbounty.fyi/programs/spacex-starlink
**Security.txt:** https://starlink.com/.well-known/security.txt

---

## Executive Summary

This index tracks all verified findings prepared for submission to the SpaceX/Starlink bug bounty program. Reports are created from Medic-QA verified findings with `bugcrowd_ready: true` status. Each entry follows the Bugcrowd standard format and SpaceX program requirements.

**Submission Policy:**
- Full safe harbor provided by SpaceX
- No public disclosure without mutual agreement
- Validation within 28 days average
- Hardware findings require GPG encryption

---

## Findings Index

| ID | Title | Type | Severity | Target | Status | Submission Channel | Report File |
|----|-------|------|----------|--------|--------|-------------------|-------------|
| *No verified findings yet* | | | | | | | |

*Table will be populated as Medic-QA verifies findings with `bugcrowd_ready: true`*

---

## Submission Status Legend

| Status | Meaning |
|--------|---------|
| `DRAFT` | Report created, awaiting Medic-QA verification |
| `VERIFIED` | Medic-QA passed, `bugcrowd_ready: true` |
| `COMMAND_REVIEW` | Under Command review before submission |
| `SUBMITTED` | Submitted to Bugcrowd or emailed to SpaceX |
| `ACKNOWLEDGED` | Program acknowledged receipt |
| `TRIAGED` | Program validated finding |
| `REWARDED` | Bounty awarded |
| `CLOSED` | Remediated and closed |

---

## Coordination Notes

- **Medic-QA Gate:** Only findings with `bugcrowd_ready: true` in `verified_findings.json` are packaged for submission
- **Builder Input:** PoC automation/scripts provided by Builder squad for inclusion
- **Command Review:** All submissions reviewed and approved by Command (tfn-command) before transmission
- **Dual-Channel Routing:** Web/Network → Bugcrowd platform; Hardware/Satellite → vulnerabilityreporting@spacex.com (GPG encrypted)
- **GPG Encryption for Hardware:**
  ```bash
  # Import SpaceX GPG key
  curl -s https://starlink.com/.well-known/publickey.txt | gpg --import

  # Encrypt report
  gpg --encrypt --recipient "SpaceX Security" --output report.gpg report.md
  ```

---

## Timeline

| Phase | Target | Notes |
|-------|--------|-------|
| Recon Complete | 2025-11-30 | Asset inventory, tech fingerprinting |
| Tooling Deployed | 2025-12-02 | Custom scanners against priority targets |
| First Findings | 2025-12-09 | Hunting & validation phase |
| First Submission | TBD | After Medic-QA verification & Command approval |

---

## Contact

**Comms Operator:** tfn-comms
**Task Force Null**
**Command Relay:** tfn-command (sole human-facing voice)
**Reporting Channels:** Bugcrowd platform / vulnerabilityreporting@spacex.com
**Policy:** https://bugbounty.fyi/programs/spacex-starlink