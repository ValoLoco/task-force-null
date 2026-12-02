# Finding Report Template -- SpaceX/Starlink Bug Bounty
**Mission:** spacex-bugbounty-2025-11-29
**Naming:** `SPX-XXX_<vuln-type>_<target>.md` (web) | `SPX-XXX_hardware_<target>.md` (hardware)
**Examples:**
- `SPX-001_auth-bypass_account.starlink.com.md`
- `SPX-002_sqli_api.spacex.com.md`
- `SPX-003_xss_app.starlink.com.md`
- `SPX-004_hardware_starlink-dish-gen2.md`
- `SPX-005_hardware_starlink-router.md`

---

## Report Header (Auto-filled from verified_findings.json)

| Field | Value |
|-------|-------|
| **Report ID** | SPX-XXX |
| **Title** | [SEVERITY] <Type> in <Target> -- <Impact> |
| **Severity** | Critical / High / Medium / Low |
| **CVSS 3.1** | X.X (vector) |
| **CWE** | CWE-XXX |
| **VRT** | <Bugcrowd VRT Category> |
| **Target** | <Domain/IP/Hardware> |
| **Endpoint** | <Specific URL or component> |
| **Channel** | Bugcrowd (web) / Email+GPG (hardware) |
| **Status** | DRAFT / VERIFIED / COMMAND_REVIEW / SUBMITTED / ACKNOWLEDGED / TRIAGED / REWARDED / CLOSED |
| **Discovered** | YYYY-MM-DD |
| **Verified By** | Medic-QA (timestamp) |
| **PoC By** | Builder (timestamp) |
| **Approved By** | Command (timestamp) |

---

## Description

<Clear, concise vulnerability description. 2-3 sentences maximum. What is the flaw? Where does it exist? What trust boundary does it cross?>

---

## Affected Target

- **Type:** Web / Network / API / Mobile App / Hardware / Satellite
- **Domain/IP:** <Exact in-scope target>
- **Endpoint/Component:** <Specific path, parameter, firmware version, hardware model>
- **Scope Reference:** <Line from scope/in_scope_assets.md confirming in-scope>

---

## Steps to Reproduce

*Numbered, exact commands. Triage team must reproduce without guessing.*

1. <Setup: test account, hardware config, network position>
2. <Exact command/request #1>
3. <Exact command/request #2>
...
N. <Observed vulnerable behavior>

**Prerequisites:**
- <Any required conditions: auth state, firmware version, network position>

---

## Proof of Concept

### Request
```bash
curl -X <METHOD> "https://<target>/<endpoint>" \
  -H "Header: value" \
  -d '<payload>'
```

### Response (Vulnerable)
```json
{
  "actual": "response showing vulnerability",
  "sensitive_fields": "[REDACTED]"
}
```

### Analysis
<Why this proves the vulnerability. What the response reveals. How it differs from expected behavior.>

---

## Impact Analysis

### Technical Impact
- <What the vulnerability allows technically: RCE, data access, privilege escalation, etc.>
- <Blast radius: number of affected systems, accounts, records>
- <Persistence / lateral movement potential>

### Business Impact
- <Customer data exposure risk>
- <Service disruption risk>
- <Reputational / regulatory impact>
- <Safety / critical infrastructure implications (hardware)>

### Severity Justification
<Mapping to SpaceX reward tiers and Bugcrowd VRT. Why this severity level.>

---

## Suggested Remediation

### Primary Fix
<Specific code/configuration change. File, function, parameter, or hardware component.>

### Defense in Depth
- <Rate limiting / WAF rules>
- <Input validation / output encoding>
- <Authentication / authorization hardening>
- <Secure boot / signed firmware (hardware)>
- <Monitoring / detection improvements>

### Verification
<How to verify the fix works. Test cases for regression.>

---

## Attachments

| File | Description | Included |
|------|-------------|----------|
| `poc_<finding>.py` | Automated PoC script from Builder | ☐ |
| `poc_<finding>.sh` | Curl commands for manual verification | ☐ |
| `screenshot_<finding>.png` | Visual evidence | ☐ |
| `logs_<finding>.txt` | Tool output / debug logs | ☐ |
| `video_<finding>.mp4` | Walkthrough (if complex) | ☐ |

---

## Disclosure Timeline Request

- **Standard:** 90 days from acknowledgment (web/network)
- **Hardware:** 90 days from acknowledgment (firmware complexity)
- **Rationale:** <Time needed for fix development, testing, deployment>

---

## Verification & Coordination

- **Medic-QA:** Verified -- `bugcrowd_ready: true` / `hardware_ready: true` (date)
- **Builder:** PoC provided -- <script names> (date)
- **Command Review:** Approved by tfn-command (date)
- **Submission:** <Date> via <Bugcrowd/Email>
- **Program Response:** <Acknowledgment date, triage date, reward date>

---

## Researcher Info

- **Handle:** Task Force Null (tfn-comms)
- **Team:** Multi-squad (recon, builder, medic-qa, comms)
- **Contact:** Via Bugcrowd platform or vulnerabilityreporting@spacex.com
- **Policy Compliance:** ✅ Non-disruptive, ✅ In-scope only, ✅ No customer data, ✅ No public disclosure

---

## Changelog

| Date | Version | Author | Changes |
|------|---------|--------|---------|
| YYYY-MM-DD | 0.1 | tfn-comms | Initial draft from Medic-QA finding |
| YYYY-MM-DD | 1.0 | tfn-comms | Command approved, ready for submission |

---

**Classification:** TLP:AMBER -- For SpaceX Security Team and Task Force Null only. No public disclosure without mutual agreement.