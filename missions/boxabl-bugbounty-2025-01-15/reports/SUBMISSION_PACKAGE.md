# Boxabl Bug Bounty Disclosure Package
**Submitted by:** Task Force Null (tfn-comms)
**Date:** 2026-11-28
**Policy Reference:** https://gcdn.boxabl.com/documents/bugbounty/Boxabl%20Policy.pdf
**Reporting Channel:** bugs@boxabl.com

---

## Cover Letter

Dear Boxabl Security Team,

We are submitting the following vulnerability reports through your responsible disclosure program. All testing was conducted in accordance with your published bug bounty policy:

- **Scope respected:** Testing limited to www.boxabl.com and publicly exposed infrastructure
- **Non-disruptive only:** No DoS, no customer data access, rate limits observed
- **Own accounts only:** Test accounts used where authentication required
- **No public disclosure:** We will not disclose publicly until mutual agreement

This package contains three findings discovered during comprehensive reconnaissance of your attack surface (92 subdomains, 35 live services, 30,834 endpoints mapped across Vercel/Next.js, Shopify, Netlify, Supabase, and other platforms).

### Findings Summary

| ID | Title | Severity | CVSS 3.1 | Status |
|----|-------|----------|----------|--------|
| **BOX-001** | User Enumeration via OTP API | Medium | 5.3 | Ready for disclosure |
| **BOX-002** | Public Supabase Storage Bucket | Medium | 5.3 | Ready for disclosure |
| **BOX-003** | GraphQL Introspection (Shopify) | Info | 0.0 | Informational only |

### Detailed Reports Included

1. **disclosure_BOX-001_user_enumeration.md**
   - Target: `https://www.boxabl.com/api/auth/otp/request`
   - Issue: OTP endpoint returns `ACCOUNT_NOT_FOUND` for non-existent emails vs success for registered emails
   - Impact: Validates investor emails → enables targeted phishing, credential stuffing
   - PoC: curl commands demonstrating error code differentiation
   - Remediation: Generic error messages, rate limiting, CAPTCHA

2. **disclosure_BOX-002_supabase_bucket.md**
   - Target: `https://brbpyhnfesrkvzqxwdwk.supabase.co/storage/v1/object/public/Installed_units/`
   - Issue: Supabase bucket `Installed_units` publicly readable with predictable `A740XXXX` naming
   - Impact: ~200+ installation photos exposed; potential PII (addresses, GPS, customer info)
   - PoC: Direct object access + enumeration methodology
   - Remediation: Private bucket + signed URLs, RLS policies, remove public access

3. **disclosure_BOX-003_graphql_introspection.md**
   - Target: `https://merch.boxabl.com/api/unstable/graphql.json`
   - Issue: GraphQL introspection enabled on Shopify Storefront API
   - Status: **Informational only** -- intended behavior for public Shopify Storefront API
   - No remediation required; documented for completeness

4. **disclosure_master_index.md** -- Master index with coordination notes

### Disclosure Timeline Request

We request a **90-day standard disclosure window** for BOX-001 and BOX-002 from the date of your acknowledgment. BOX-003 is informational and requires no action.

### Verification Notes

- **BOX-001 & BOX-002:** Verified during reconnaissance phase (intel.md). Additional validation of rate limits (BOX-001) and full bucket enumeration with PII assessment (BOX-002) was completed during the hunting phase by our Medic-QA team.
- **BOX-003:** Confirmed as intended Shopify Storefront API behavior -- not a vulnerability.

### Researcher Information

- **Handle:** Task Force Null (tfn-comms)
- **Team:** Multi-squad security research (recon, builder, medic-qa, comms)
- **Contact:** Via this email thread (bugs@boxabl.com)
- **Preferred Communication:** Email through this channel

### Policy Compliance

- ✅ Reports in English, well-written
- ✅ Proof of Concept code included for triage
- ✅ Details: how identified, suggested impact rating, potential remediations
- ✅ Not just automated tool output
- ✅ Disclosure timeline intentions stated
- ✅ No public disclosure before mutual agreement

---

We look forward to your acknowledgment and working with you on remediation.

Respectfully,

**Task Force Null -- Comms Operator**  
tfn-comms  
https://gcdn.boxabl.com/documents/bugbounty/Boxabl%20Policy.pdf