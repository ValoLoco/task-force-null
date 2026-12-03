# Mission: SpaceX/Starlink Bug Bounty
**Mission ID:** spacex-bugbounty-2025-11-29
**Commander:** tfn-command
**Status:** ACTIVE
**Priority:** CRITICAL
**Platform:** Bugcrowd (https://bugcrowd.com/engagements/spacex)

## Commander's Intent
Execute comprehensive bug bounty hunting against SpaceX/Starlink scope using proven TFN tooling. Target web/network assets (up to $50k) and hardware/product targets (up to $100k). Focus on high-impact classes: RCE, SQLi, Auth Bypass, Privilege Escalation.

## Scope (from Bugcrowd/bugbounty.fyi)

### In-Scope Web/Network Targets
- **\*.spacex.com** (except shop.spacex.com)
- **\*.starlink.com** (except gear.starlink.com, customer.*.isp.starlink.com)
- Official Starlink iOS and Android apps
- **Specific IP ranges:**
  - 4.7.106.0/28
  - 4.34.86.130/31, 4.34.86.132/31, 4.34.86.134/32
  - 63.208.93.16/29
  - 66.9.191.192/28
  - 135.129.252.112/31
  - 135.129.254.0/24
  - 164.152.165.0/24
  - 192.31.242.0/23
  - 199.175.188.0/24
  - 206.214.224.139/32, 206.214.224.233/32
  - 206.214.229.128/27, 206.214.229.4/30
  - 206.214.239.8/30
  - 2620:134:b000::/40

### In-Scope Product/Infrastructure Targets (report to vulnerabilityreporting@spacex.com)
- Hardware you own/authorized: Starlink Dish, Router
- *.starlinkisp.net (excluding customer.*.pop.starlinkisp.net)
- 2620:134:b000::/40

### Explicitly Out of Scope
- shop.spacex.com, gear.starlink.com
- customer.*.pop.starlinkisp.net, customer.*.isp.starlink.com
- Customer IP ranges (extensive list in policy)
- Physical attacks on infrastructure
- DoS, social engineering, self-XSS, open redirects, missing security headers, TLS issues, etc. (full list in policy)

## Reward Structure
| Category | Vulnerability | Max Reward |
|----------|---------------|------------|
| Web/Network | RCE, SQLi, Auth Bypass | $50,000 |
| Web/Network | Vertical Priv Esc | $50,000 |
| Web/Network | Horizontal Priv Esc | $10,000 |
| Web/Network | XSS | $10,000 |
| Web/Network | CSRF | $5,000 |
| Product/Hardware | Starlink Dish/Satellite/Router | $100,000 (case-by-case) |

## Program Stats
- 256 rewarded vulnerabilities
- Average payout: $1,397.61
- 172 active researchers
- Validation within 28 days
- Full safe harbor

## Rules of Engagement
- Non-disruptive testing only
- No customer data access
- No chaining exploits on satellites/critical infrastructure
- Hardware findings → vulnerabilityreporting@spacex.com (GPG encrypted)
- Web findings → Bugcrowd platform
- Give reasonable time to fix before disclosure

## Success Criteria
1. Complete asset inventory for in-scope domains/IPs
2. Technology fingerprinting (Next.js, GraphQL, APIs, mobile app endpoints)
3. Auth flow analysis (Starlink account, SpaceX account)
4. API endpoint enumeration and testing
5. Custom tooling deployed against priority targets
6. Verified findings ready for Bugcrowd submission

## Squad Assignments
- **RECON**: Asset discovery, subdomain enum, tech fingerprinting, IP range mapping
- **BUILDER**: Deploy existing tools (nextjs-multi-scanner, graphql-tester, auth-flow-automation, investment-tester adapted)
- **MEDIC-QA**: Finding validation, false-positive reduction, PoC refinement
- **COMMS**: Bugcrowd submission packaging, disclosure coordination

## Timeline
- Phase 1 (Recon): 24-48 hours
- Phase 2 (Tooling deployment): 24-48 hours
- Phase 3 (Hunting & Validation): 1-2 weeks
- Phase 4 (Submission): Ongoing

## References
- Program: https://bugcrowd.com/engagements/spacex
- Scope details: https://bugbounty.fyi/programs/spacex-starlink
- Hardware reporting: vulnerabilityreporting@spacex.com
- GPG key: https://starlink.com/.well-known/publickey.txt
- Security.txt: https://starlink.com/.well-known/security.txt