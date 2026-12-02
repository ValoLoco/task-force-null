# Bugcrowd Submission Template -- Web/Network Findings
**Mission:** spacex-bugbounty-2025-11-29
**Platform:** Bugcrowd (https://bugcrowd.com/engagements/spacex)
**Program:** SpaceX/Starlink
**Use For:** All web, network, API, mobile app findings (in-scope domains/IPs)

---

## Submission Form Fields (Pre-filled)

### Required Fields

**Title:**
```
[SEVERITY] <Vulnerability Type> in <Target Domain/Endpoint> -- <Brief Impact>
```
*Example:* `[HIGH] Authentication Bypass in account.starlink.com/api/v1/auth -- Account Takeover`

**Vulnerability Rating Taxonomy (VRT):**
Select the most specific VRT category:
- `Server Security Misconfiguration` → `Improper Access Control` → `Authentication Bypass`
- `Injection` → `SQL Injection`
- `Injection` → `Code Injection` → `Remote Code Execution`
- `Broken Access Control` → `Privilege Escalation` → `Vertical`
- `Broken Access Control` → `Privilege Escalation` → `Horizontal`
- `Cross-Site Scripting (XSS)` → `Reflected` / `Stored` / `DOM-based`
- `Cross-Site Request Forgery (CSRF)`
- `Information Disclosure` → `Exposed Sensitive Data`

**Severity:**
- `Critical` -- RCE, SQLi, Auth Bypass (up to $50,000)
- `High` -- Vertical Privilege Escalation (up to $50,000)
- `Medium` -- Horizontal Privilege Escalation, XSS (up to $10,000)
- `Low` -- CSRF, Info Disclosure (up to $5,000)

**Affected Target:**
- Domain: `*.spacex.com` / `*.starlink.com` / `*.starlinkisp.net`
- Specific endpoint: `https://<subdomain>.<domain>/<path>`
- OR IP range from scope (e.g., `135.129.254.0/24`)

**Description:**
```
<Clear, concise vulnerability description. What is the flaw? Where does it exist? What trust boundary does it cross?>
```

**Steps to Reproduce:**
```
1. <Exact step 1 with command/request>
2. <Exact step 2 with command/request>
3. <Exact step 3 with command/request>
...
N. <Observed vulnerable behavior>
```
*All steps must be reproducible by triage team. Include exact curl commands, headers, payloads.*

**Proof of Concept:**
```
# Working curl/HTTP request
curl -X <METHOD> "https://<target>/<endpoint>" \
  -H "Header: value" \
  -d '<payload>'

# Expected vulnerable response
<Paste actual response showing vulnerability>
```
*Include request AND response. Redact sensitive data (tokens, PII) with [REDACTED].*

**Impact:**
```
<Business and technical impact. Be specific:
- What can an attacker achieve?
- What data/systems are exposed?
- What is the blast radius?
- Quantify where possible (accounts, records, systems)>
```

**Remediation:**
```
<Specific fix recommendations:
- Code/configuration change needed
- Where to apply the fix
- Any defense-in-depth suggestions
- Reference to secure coding practices>
```

---

### Optional Fields

**Attachments:**
- Screenshots (PNG/JPG)
- PoC scripts (.py, .sh, .js)
- Log files (.log, .txt)
- Video walkthrough (MP4, max 100MB)

**CWE ID:** (e.g., `CWE-287`, `CWE-89`, `CWE-79`, `CWE-352`)

**CVSS 3.1 Score:** (Calculate at https://www.first.org/cvss/calculator/3.1)

**Discovered During:** `Authorized bug bounty testing per SpaceX program policy`

**Testing Account:** `Researcher-owned test account` (if applicable)

---

## Pre-Submission Checklist

- [ ] Medic-QA verification: `bugcrowd_ready: true` in `verified_findings.json`
- [ ] Title follows format: `[SEVERITY] <Type> in <Target> -- <Impact>`
- [ ] VRT category selected correctly
- [ ] Severity matches SpaceX reward tiers
- [ ] Affected target is in-scope (check scope/in_scope_assets.md)
- [ ] Steps to reproduce are numbered, exact, reproducible
- [ ] PoC includes working curl command + actual response
- [ ] Impact analysis covers business + technical impact
- [ ] Remediation is specific and actionable
- [ ] No customer data accessed
- [ ] No disruptive testing performed
- [ ] Sensitive data redacted in PoC/attachments
- [ ] Command review completed (tfn-command approval)
- [ ] Report file saved as `SPX-XXX_<vuln-type>_<target>.md` in reports/

---

## Submission URL

**Bugcrowd Platform:** https://bugcrowd.com/engagements/spacex

Log in → New Submission → Fill form → Attach files → Submit

---

## Post-Submission Tracking

Update `submission_index.md` with:
- Submission ID (from Bugcrowd)
- Date submitted
- Status: SUBMITTED → ACKNOWLEDGED → TRIAGED → REWARDED → CLOSED
- Any program communications