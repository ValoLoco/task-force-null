# Mission: Boxabl Bug Bounty Recon
**Mission ID:** boxabl-bugbounty-2025-01-15
**Commander:** tfn-command
**Status:** ACTIVE
**Priority:** HIGH

## Commander's Intent
Map the complete in-scope attack surface for Boxabl's bug bounty program (marketing site + public infrastructure) and produce a prioritized target list for vulnerability hunting. Focus on high-impact classes: auth bypass, IDOR, RCE, SSRF, business logic flaws.

## Scope (from Policy)
**In Scope:**
- www.boxabl.com (marketing site)
- Publicly exposed infrastructure supporting Boxabl products/operations

**Out of Scope:**
- Third-party business applications
- Non-production environments (unless impacting production)
- Config/best practices (SPF/DMARC, CORS, headers, TLS ciphers)
- DoS
- Info disclosure (file paths, unless sensitive)
- Clickjacking
- Email/account policies
- Theoretical/self-XSS without exploit evidence

## Rules of Engagement
- Non-disruptive testing only
- No customer data access -- use own accounts only
- No public disclosure before mutual agreement
- Report via: bugs@boxabl.com

## Success Criteria
1. Complete asset inventory (subdomains, IPs, CDN, tech stack)
2. Endpoint catalog with parameter mapping
3. Auth flow analysis (login, reset, session, OAuth)
4. Prioritized target list ranked by CVSS potential
5. `intel.md` deliverable for hunter consumption

## Squad Assignments
- **RECON** (tfn-recon): Asset discovery, fingerprinting, endpoint enumeration → `intel.md`
- **BUILDER** (tfn-builder): Tooling/scripts for automated testing (if needed)
- **MEDIC-QA** (tfn-medic-qa): Finding verification, false-positive reduction
- **COMMS** (tfn-comms): Disclosure drafting, report formatting

## Timeline
- Phase 1 (Recon): 24-48 hours
- Phase 2 (Hunting): TBD based on intel
- Phase 3 (Verification & Reporting): TBD

## References
- Policy: https://gcdn.boxabl.com/documents/bugbounty/Boxabl%20Policy.pdf
- Reporting: bugs@boxabl.com