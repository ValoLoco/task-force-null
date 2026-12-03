# Disclosure Master Index -- Boxabl Bug Bounty 2025-01-15

**Reporting Period:** 2026-11-28
**Assignee:** tfn-comms (Task Force Null -- Comms Operator)
**Reporting Email:** bugs@boxabl.com
**Policy Reference:** https://gcdn.boxabl.com/documents/bugbounty/Boxabl%20Policy.pdf

---

## Executive Summary

This disclosure package contains three reports corresponding to verified findings from the Boxabl bug bounty reconnaissance engagement. All reports follow Boxabl's preferred disclosure format and include Proof of Concept commands, impact analysis, and suggested remediation. Disclosure timeline requests are set at 90 days standard for findings requiring remediation; BOX-003 is informational only.

---

## Findings Index

| ID | Title | Severity | Status | Disclosure Timeline |
|----|-------|----------|--------|---------------------|
| **BOX-001** | User Enumeration via OTP API | Medium (CVSS 5.3) | Draft -- pending Medic-QA rate limit confirmation | 90 days |
| **BOX-002** | Public Supabase Storage Bucket | Medium (CVSS 5.3) | Draft -- pending Medic-QA enumeration results | 90 days |
| **BOX-003** | GraphQL Introspection (Shopify Storefront) | Info (CVSS 0.0) | Verified -- intended behavior | N/A (documentation only) |

---

## Report Details

### 1. disclosure_BOX-001_user_enumeration.md
- **Target:** `https://www.boxabl.com/api/auth/otp/request`
- **Issue:** OTP endpoint differentiates between existing and non-existing emails via `ACCOUNT_NOT_FOUND` error code, enabling user enumeration
- **PoC:** curl commands showing ACCOUNT_NOT_FOUND vs success response differentiation
- **Impact:** Validates registered investor emails → enables targeted phishing, credential stuffing
- **Remediation:** Generic error message, rate limiting, CAPTCHA
- **Researcher Handle:** Task Force Null / tfn-comms
- **Verification:** Recon verified -- awaiting Medic-QA rate limit confirmation

### 2. disclosure_BOX-002_supabase_bucket.md
- **Target:** `https://brbpyhnfesrkvzqxwdwk.supabase.co/storage/v1/object/public/Installed_units/`
- **Issue:** Supabase storage bucket `Installed_units` is publicly readable with predictable object names (`A740XXXX`)
- **PoC:** Direct object access + enumeration methodology using predictable naming pattern
- **Impact:** ~200+ installation photos exposed; potential PII (addresses, customer info, GPS)
- **Remediation:** Private bucket + signed URLs, RLS policies, remove public access
- **Researcher Handle:** Task Force Null / tfn-comms
- **Verification:** Recon verified -- awaiting Medic-QA enumeration results

### 3. disclosure_BOX-003_graphql_introspection.md
- **Target:** `https://merch.boxabl.com/api/unstable/graphql.json`
- **Issue:** GraphQL introspection enabled on Shopify Storefront API (by design)
- **PoC:** curl introspection query returning full schema (200+ types)
- **Impact:** None -- intended behavior for public API consumers; Shopify Storefront API introspection is designed for third-party tooling
- **Remediation:** None required -- intended design
- **Researcher Handle:** Task Force Null / tfn-comms
- **Verification:** Recon verified

---

## Coordination Notes

- **Medic-QA Verification:** BOX-001 and BOX-002 drafts are pending Medic-QA validation of rate limit thresholds (BOX-001) and complete bucket enumeration with PII assessment (BOX-002). Finalization will occur after Medic-QA completes their validation and reports back.
- **Builder Input:** The Builder team may provide additional PoC automation for inclusion in final reports.
- **Command Review:** All reports reviewed and approved by Command (tfn-command) before transmission to Boxabl.
- **No Public Disclosure:** Per Boxabl bug bounty policy, no public disclosure before mutual agreement with Boxabl.
- **Submission:** Reports submitted to `bugs@boxabl.com` per Boxabl bug bounty policy.

---

## Timeline Summary

- **Discovery Date:** 2026-11-28
- **ReconCompletion:** 2026-11-28
- **Draft Preparation:** 2026-11-28 (this session)
- **Medic-QA Verification:** Pending (target: within 5 business days)
- **Boxabl Submission:** After Medic-QA sign-off and Command approval
- **Disclosure Window:** 90 days standard for BOX-001 and BOX-002 upon submission

---

## Contact

**Comms Operator:** tfn-comms  
**Task Force Null**  
**Reporting Channel:** bugs@boxabl.com  
**Policy:** https://gcdn.boxabl.com/documents/bugbounty/Boxabl%20Policy.pdf

---