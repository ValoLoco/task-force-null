# Bugcrowd Submission Template -- Hardware/Satellite Findings
**Mission:** spacex-bugbounty-2025-11-29
**Channel:** Email to vulnerabilityreporting@spacex.com (GPG ENCRYPTED)
**Program:** SpaceX/Starlink Hardware & Infrastructure
**GPG Key:** https://starlink.com/.well-known/publickey.txt
**Use For:** Starlink Dish, Router, Satellite, *.starlinkisp.net (excl. customer.*.pop.starlinkisp.net), IPv6 2620:134:b000::/40

---

## IMPORTANT: GPG Encryption Required

**All hardware reports MUST be GPG encrypted before sending.**

```bash
# 1. Import SpaceX public key (one-time)
curl -s https://starlink.com/.well-known/publickey.txt | gpg --import

# 2. Verify key imported
gpg --list-keys "SpaceX Security"

# 3. Encrypt report
gpg --encrypt --recipient "SpaceX Security" --output SPX-XXX_hardware_<target>.gpg SPX-XXX_hardware_<target>.md

# 4. Email the .gpg file to vulnerabilityreporting@spacex.com
# Subject: [SpaceX Bug Bounty] SPX-XXX -- <Title>
```

**DO NOT send unencrypted hardware findings.**

---

## Email Template

### Subject Line
```
[SpaceX Bug Bounty] SPX-XXX -- [SEVERITY] <Vulnerability Type> in <Target> -- <Brief Impact>
```
*Example:* `[SpaceX Bug Bounty] SPX-005 -- [CRITICAL] RCE in Starlink Dish Firmware -- Root Shell Access`

### Email Body
```
Dear SpaceX Security Team,

We are submitting the following hardware vulnerability report through your responsible disclosure program (vulnerabilityreporting@spacex.com). All testing was conducted in accordance with your published bug bounty policy:

- Scope respected: Testing limited to researcher-owned/authorized Starlink hardware
- Non-disruptive only: No DoS, no customer data access, no satellite interference
- Authorized hardware only: User-owned Dish/Router, no third-party equipment
- No public disclosure: We will not disclose publicly until mutual agreement
- Full safe harbor: We acknowledge and accept your program terms

The encrypted report (SPX-XXX_hardware_<target>.gpg) is attached. The GPG key used is from https://starlink.com/.well-known/publickey.txt.

### Summary
- **Report ID:** SPX-XXX
- **Title:** <Title from report>
- **Severity:** <Critical/High/Medium/Low>
- **Target:** <Hardware model / IP range / domain>
- **Category:** Hardware / Satellite / Infrastructure
- **Max Reward Tier:** $100,000 (case-by-case, per SpaceX program)

### Researcher Information
- **Handle:** Task Force Null (tfn-comms)
- **Team:** Multi-squad security research (recon, builder, medic-qa, comms)
- **Contact:** Via this email thread (vulnerabilityreporting@spacex.com)
- **Preferred Communication:** Email through this channel

### Disclosure Timeline Request
We request a **90-day standard disclosure window** from the date of your acknowledgment, given the complexity of hardware/firmware remediation.

### Verification Notes
- **Medic-QA Status:** Verified -- `bugcrowd_ready: true` (or `hardware_ready: true`)
- **Builder Input:** PoC automation/scripts included in encrypted attachment
- **Command Review:** Approved by tfn-command before transmission

We look forward to your acknowledgment and working with you on remediation.

Respectfully,

**Task Force Null -- Comms Operator**
tfn-comms
```

---

## Report Structure (Markdown, then encrypted)

### Required Sections

**Title:**
```
[SEVERITY] <Vulnerability Type> in <Hardware Target> -- <Brief Impact>
```
*Example:* `[CRITICAL] Firmware RCE in Starlink Dish Gen2 (UTM) -- Unauthenticated Root Shell`

**Severity:** `Critical` / `High` / `Medium` / `Low`
- SpaceX hardware max: $100,000 (case-by-case)

**Affected Target:**
- Hardware: `Starlink Dish Gen2 (UTM)`, `Starlink Router Gen3`, `Starlink Satellite`
- Firmware version: `v2024.xx.xx`
- OR Network: `*.starlinkisp.net`, `2620:134:b000::/40`

**Description:**
```
<Clear vulnerability description. What hardware component? What firmware/software layer? What trust boundary is crossed?>
```

**Steps to Reproduce:**
```
1. <Hardware setup: Dish model, firmware version, network config>
2. <Exact step 1 with command/physical action>
3. <Exact step 2 with command/physical action>
...
N. <Observed vulnerable behavior>
```
*Must be reproducible by SpaceX hardware team. Include hardware setup details.*

**Proof of Concept:**
```
# Commands, scripts, or physical procedures
# Include actual output showing vulnerability
# Redact any sensitive data (MACs, keys, customer IDs) with [REDACTED]
```

**Impact:**
```
<Business and technical impact:
- What can an attacker achieve on the hardware?
- Persistence? Lateral movement to network/satellite?
- Customer data exposure?
- Safety/critical infrastructure implications?
- Blast radius quantification>
```

**Remediation:**
```
<Specific fix recommendations:
- Firmware/software change needed
- Hardware mitigation (if software fix insufficient)
- Defense-in-depth suggestions
- Secure boot / signed firmware considerations
- OTA update mechanism considerations>
```

**Attachments (inside encrypted .gpg):**
- PoC scripts (.py, .sh, .c)
- Firmware analysis logs
- Hardware photos (if physical access required)
- UART/debug logs
- Video walkthrough (if small)

---

## Pre-Submission Checklist

- [ ] Medic-QA verification: `hardware_ready: true` in `verified_findings.json`
- [ ] Title follows format: `[SEVERITY] <Type> in <Target> -- <Impact>`
- [ ] Severity justified for hardware tier ($100k case-by-case)
- [ ] Target is in-scope hardware/infrastructure (check scope/in_scope_assets.md)
- [ ] Steps to reproduce include hardware setup details
- [ ] PoC includes actual commands/output (redacted)
- [ ] Impact analysis covers hardware-specific risks
- [ ] Remediation addresses firmware/hardware constraints
- [ ] No customer data accessed
- [ ] No disruptive testing (no satellite interference, no DoS)
- [ ] No chaining exploits on critical infrastructure
- [ ] Sensitive data redacted
- [ ] Command review completed (tfn-command approval)
- [ ] Report file saved as `SPX-XXX_hardware_<target>.md` in reports/
- [ ] GPG encrypted to `SPX-XXX_hardware_<target>.gpg`
- [ ] Email sent to vulnerabilityreporting@spacex.com with .gpg attachment

---

## Post-Submission Tracking

Update `submission_index.md` with:
- Submission ID (from SpaceX response)
- Date emailed
- GPG key fingerprint used
- Status: SUBMITTED → ACKNOWLEDGED → TRIAGED → REWARDED → CLOSED
- Any program communications

---

## References

- Hardware Reporting: vulnerabilityreporting@spacex.com
- GPG Key: https://starlink.com/.well-known/publickey.txt
- Program Policy: https://bugbounty.fyi/programs/spacex-starlink
- Security.txt: https://starlink.com/.well-known/security.txt