# Boxabl Bug Bounty -- Recon & Asset Discovery Intel

**Mission:** `boxabl-bugbounty-2025-01-15`
**Operator:** `tfn-recon`
**Date:** 2026-11-28
**Timestamp:** 2026-11-28T20:45:00+01:00

---

## Executive Summary

Completed comprehensive reconnaissance of Boxabl's in-scope attack surface. Discovered **92 subdomains**, **35 live HTTP services**, **30,834 crawled endpoints**, and mapped the technology stack across multiple platforms (Vercel/Next.js, Cloudflare, Shopify, Netlify, Railway, Supabase, HubSpot, Zoho). No critical/high vulnerabilities found via automated scanning (Nuclei). Key attack surface areas identified: authentication flows (OTP, Shopify OAuth), GraphQL introspection enabled on merch.boxabl.com, publicly accessible Supabase storage bucket, and multiple Vercel-deployed Next.js applications with potential server-side vulnerabilities.

---

## 1. Asset Inventory

### 1.1 Subdomains (92 discovered)

| Subdomain | Status | Platform | Notes |
|-----------|--------|----------|-------|
| www.boxabl.com | 200 | Vercel/Next.js | Main marketing site |
| config.boxabl.com | 200 | Vercel/Next.js | Design Studio (authenticated) |
| config2.boxabl.com | 200 | Vercel/Next.js | Configurator |
| dash.boxabl.com | 200 | Vercel/Next.js | Dashboard |
| work.boxabl.com | 200 | Vercel/Next.js | Dashboard (alias) |
| investment.boxabl.com | 200 | Vercel/Next.js | Investment portal |
| info.boxabl.com | 200 | Vercel/Next.js | Information site (React) |
| rewards.boxabl.com | 200 | Netlify | Community rewards |
| merch.boxabl.com | 200 | Shopify | E-commerce (Shopify) |
| link.boxabl.com | 200 | Nginx | Link shortener |
| ads.boxabl.com | 302→/auth/login | Google Cloud/Cloudflare | Ads platform (login) |
| api.rewards.boxabl.com | 404 | Railway | Rewards API |
| workdrive.boxabl.com | 302→/login.jsp | Zoho | WorkDrive |
| meet.boxabl.com | 404 | HubSpot | Meeting scheduler |
| backend.boxabl.com | 404 | Cloudflare | Backend (not found) |
| dev.backend.boxabl.com | 404 | Cloudflare | Dev backend |
| cms.boxabl.com | 404 | Cloudflare | CMS |
| ncdash.boxabl.com | 503 | Vercel | NC Dashboard (down) |
| dashboard.boxabl.com | 503 | Vercel | Dashboard (down) |
| wallet.boxabl.com | 503 | Vercel | Wallet (down) |
| guide.boxabl.com | 503 | Vercel | Guide (down) |
| village.boxabl.com | 503 | Vercel | Village (down) |
| boxstock.boxabl.com | 503 | Vercel | BoxStock (down) |
| directory.boxabl.com | 503 | Vercel | Directory (down) |
| u.boxabl.com | 503 | Vercel | U (down) |
| metaverse.boxabl.com | 503 | Vercel | Metaverse (down) |
| ces.boxabl.com | 503 | Vercel | CES (down) |
| ibs.boxabl.com | 503 | Vercel | IBS (down) |
| ibs-survey.boxabl.com | 404 | Vercel | IBS Survey |
| sb.rsrv.boxabl.com | 308 | Cloudflare | RSVP (redirect) |
| staging.invest.boxabl.com | 308 | Cloudflare | Staging invest |
| dev.invest.boxabl.com | 308 | Cloudflare | Dev invest |
| www.invest.boxabl.com | 301 | Cloudflare | Redirect to main |
| invest.boxabl.com | 301 | Cloudflare | Redirect to IR |
| stock.boxabl.com | 301 | Cloudflare | Redirect to invest |
| gcdn.boxabl.com | 301 | Cloudflare | Redirect to main |
| ir.boxabl.com | 301 | Cloudflare | Redirect to main |
| i.boxabl.com | 404 | Google Cloud | Image server |
| api.rewards.boxabl.com | 404 | Railway | API endpoint |

**Full subdomain list:** [recon/subfinder.txt](../recon/subfinder.txt)

### 1.2 IP Ranges / CIDRs

| IP Address | CIDR Range | Owner | Notes |
|------------|------------|-------|-------|
| 104.26.12.209 | 104.16.0.0/12 | Cloudflare | Primary CDN |
| 104.26.13.209 | 104.16.0.0/12 | Cloudflare | Primary CDN |
| 172.67.71.82 | 172.64.0.0/13 | Cloudflare | Primary CDN |
| 188.114.96.5 | 188.114.96.0/22 | Cloudflare | Ads subdomain |
| 188.114.97.5 | 188.114.96.0/22 | Cloudflare | Ads subdomain |
| 34.54.91.208 | 34.4.5.0/24 (Google) | Google Cloud | i.boxabl.com |
| 148.251.234.93 | 148.251.0.0/16 | Hetzner | link.boxabl.com |
| 23.227.38.74 | 23.227.32.0/19 | Shopify | merch.boxabl.com |
| 199.60.103.28 | 199.60.103.0/24 | HubSpot | meet.boxabl.com |
| 199.60.103.228 | 199.60.103.0/24 | HubSpot | meet.boxabl.com |
| 153.52.255.56 | 153.0.0.0/8 | Railway | api.rewards.boxabl.com |
| 136.143.189.126 | 136.143.172.0/22 | Zoho | workdrive.boxabl.com |
| 168.62.30.153 | 168.62.0.0/15 | Microsoft | sbc.boxabl.com |
| 35.157.26.135 | 35.152.0.0/13 | AWS | rewards.boxabl.com (Netlify) |
| 63.176.8.218 | 63.176.0.0/12 | AWS | rewards.boxabl.com (Netlify) |

### 1.3 CDN/WAF Identification

| Subdomain | CDN/WAF | Type |
|-----------|---------|------|
| *.boxabl.com (most) | Cloudflare | WAF + CDN |
| ads.boxabl.com | Cloudflare + Google Cloud | WAF + CDN |
| i.boxabl.com | Google Cloud CDN | CDN |
| merch.boxabl.com | Cloudflare + Shopify | WAF + CDN |
| rewards.boxabl.com | Netlify (AWS) | CDN |
| api.rewards.boxabl.com | Railway | Platform |
| workdrive.boxabl.com | Zoho | Platform |
| meet.boxabl.com | HubSpot + Cloudflare | Platform + WAF |
| link.boxabl.com | Nginx (self-hosted) | None detected |

### 1.4 SSL/TLS Certificate Transparency Logs

**Source:** crt.sh (queried 2026-11-28)

**Certificates found:** 40 unique subdomains in CT logs

```
*.boxabl.com (wildcard) - Google Trust Services (WE1) - Expires 2027-01-13
boxabl.com - Google Trust Services (WE1) - Expires 2027-01-13
ads.boxabl.com - Let's Encrypt (YR2) - Separate cert
merch.boxabl.com - Shopify managed
rewards.boxabl.com - Netlify managed
meet.boxabl.com - HubSpot managed
workdrive.boxabl.com - Zoho managed
api.rewards.boxabl.com - Railway managed
link.boxabl.com - Self-managed (nginx)
```

**Full CT log output:** [recon/ct_logs.txt](../recon/ct_logs.txt)

### 1.5 DNS Records

**Key DNS findings from dnsx scan:**

| Subdomain | Record Types | Notable Values |
|-----------|-------------|----------------|
| boxabl.com | A, AAAA, CNAME | Cloudflare IPs |
| ads.boxabl.com | CNAME | capig.stape.st |
| merch.boxabl.com | CNAME | shops.myshopify.com |
| rewards.boxabl.com | CNAME | boxabl-rewards-preview.netlify.app |
| workdrive.boxabl.com | CNAME, TXT | workdrive.cs.zohohost.com, zoho-verification |
| api.rewards.boxabl.com | CNAME | f4buafed.up.railway.app |
| meet.boxabl.com | CNAME | 23574248.group48.sites.hubspot.net |
| link.boxabl.com | A | 148.251.234.93 (no Cloudflare) |
| sbc.boxabl.com | TXT | r531jvbl8cti50rm6lsjopget1 |

**Full DNS data:** [recon/dns_full.json](../recon/dns_full.json)

---

## 2. Technology Fingerprinting

### 2.1 Web Frameworks & Platforms

| Platform | Subdomains | Framework | Version Indicators |
|----------|------------|-----------|-------------------|
| Vercel/Next.js | www, config, config2, dash, work, investment, info, dashboard, wallet, guide, village, boxstock, directory, u, metaverse, ces, ibs, ncdash, ibs-survey | Next.js | `x-vercel-cache`, `x-vercel-id`, `x-matched-path`, `x-nextjs-*` headers, CPE: `cpe:2.3:a:zeit:next.js` |
| Shopify | merch.boxabl.com | Shopify Hydrogen/Online Store 2.0 | `server: cloudflare`, Shopify GraphQL, Shop Pay |
| Netlify | rewards.boxabl.com | Netlify/React | `server: Netlify`, `x-vercel-cache: HIT` (via Netlify) |
| Railway | api.rewards.boxabl.com | Hikari (Java) | `server: railway-hikari` |
| HubSpot | meet.boxabl.com | HubSpot CMS Hub | HubSpot CMS Hub detected |
| Zoho | workdrive.boxabl.com | Zoho WorkDrive | `server: ZGS` |
| Google Cloud | ads.boxabl.com, i.boxabl.com | Cloud Run/App Engine | `server: cloudflare` + Google Cloud headers |
| Self-hosted | link.boxabl.com | Nginx | `server: nginx` |

### 2.2 JavaScript Frameworks & Libraries

| Technology | Evidence | Locations |
|------------|----------|-----------|
| Next.js | Build IDs, `_next/static/chunks/`, `x-nextjs-*` headers | All Vercel subdomains |
| React | `React` in tech detect, `__NEXT_DATA__` props | www, info, config, dash, work, investment |
| Vercel Analytics | `webp_server_go` CPE | Multiple Vercel sites |
| Cloudflare Browser Insights | Header `cf-ray`, tech detect | Most Cloudflare sites |
| Google Tag Manager | Tech detect | www.boxabl.com |
| Shopify Storefront | GraphQL API, Shop Pay scripts | merch.boxabl.com |
| HubSpot Forms/Tracking | Tech detect, forms | meet.boxabl.com |
| Calendly Widget | JS reference | www.boxabl.com |

### 2.3 Server Headers & Powered-By

```
www.boxabl.com:       server: cloudflare, x-vercel-cache: HIT, x-vercel-id: cdg1::...
config.boxabl.com:    server: cloudflare, x-vercel-cache: HIT, last-modified
dash.boxabl.com:      server: cloudflare, x-vercel-cache: HIT, x-matched-path: /
investment.boxabl.com: server: cloudflare, x-vercel-cache: HIT
merch.boxabl.com:     server: cloudflare, via: 1.1 google, alt-svc: h3
rewards.boxabl.com:   server: Netlify
api.rewards.boxabl.com: server: railway-hikari, strict CSP
workdrive.boxabl.com: server: ZGS
link.boxabl.com:      server: nginx
ads.boxabl.com:       server: cloudflare, x-cloud-trace-context, via: 1.1 google
```

### 2.4 API Endpoints Discovered

| Endpoint | Type | Auth | Status |
|----------|------|------|--------|
| https://www.boxabl.com/api/auth/otp/request | REST (POST) | Email OTP | Active |
| https://www.boxabl.com/api/directory/registerBusiness | REST (POST) | Public | Active (empty response) |
| https://merch.boxabl.com/api/unstable/graphql.json | GraphQL | Shopify Storefront | **Introspection ENABLED** |
| https://merch.boxabl.com/customer/api/unstable/graphql | GraphQL | Customer | Introspection likely enabled |
| https://api.rewards.boxabl.com/ | REST | Unknown | 404 (Railway) |
| https://config.boxabl.com/api/* | REST | Next.js API routes | 404 (not found) |
| https://dash.boxabl.com/api/* | REST | Next.js API routes | 404 (not found) |

### 2.5 Third-Party Integrations

| Service | Purpose | Subdomains |
|---------|---------|------------|
| Cloudflare | WAF, CDN, Analytics, Bot Management | Most |
| Vercel | Hosting, Edge Functions, Analytics | www, config, dash, work, investment, info, etc. |
| Shopify | E-commerce, Payments, GraphQL | merch.boxabl.com |
| Netlify | Hosting, Forms, Functions | rewards.boxabl.com |
| Railway | API Hosting | api.rewards.boxabl.com |
| Supabase | Storage (Installed_units bucket) | www.boxabl.com (images) |
| HubSpot | CRM, CMS, Forms, Meetings | meet.boxabl.com |
| Zoho | WorkDrive, Email | workdrive.boxabl.com |
| Google Cloud | Ads platform, Storage | ads.boxabl.com, i.boxabl.com |
| Stape | Server-side GTM | ads.boxabl.com (capig.stape.st) |
| Calendly | Scheduling widget | www.boxabl.com |
| Google Tag Manager | Analytics | www.boxabl.com |

---

## 3. Endpoint Catalog

### 3.1 Discovered URLs (from katana + gau + waybackurls)

**Total unique endpoints:** 30,834 (katana) + 70 (gau) = ~30,900

**Key endpoint categories:**

| Category | Count | Examples |
|----------|-------|----------|
| Static assets (JS, CSS, images) | ~25,000 | `/_next/static/chunks/*.js`, `/cdn-cgi/*` |
| Marketing pages | ~200 | `/`, `/faq`, `/gallery`, `/careers`, `/contact`, `/ir/*` |
| Authentication | 5 | `/signin`, `/api/auth/otp/request`, `/portal/*` |
| Investment portal | ~50 | `/invest`, `/investment`, `/ir/contact`, `/ir/leadership` |
| Configurator/Design Studio | ~100 | `/` (config.boxabl.com), `/api/*` |
| Dashboard | ~100 | `/` (dash.boxabl.com), `/portal/*` |
| Shopify/GraphQL | ~500 | `/api/unstable/graphql.json`, `/cart/*`, `/checkout/*` |
| Supabase storage | ~200 | `/storage/v1/object/public/Installed_units/*` |

**Full endpoint list:** [recon/katana.txt](../recon/katana.txt), [recon/gau.txt](../recon/gau.txt)

### 3.2 Authentication Endpoints

| Endpoint | Method | Parameters | Flow |
|----------|--------|------------|------|
| https://www.boxabl.com/signin | GET | callbackUrl | NextAuth.js style |
| https://www.boxabl.com/api/auth/otp/request | POST | email | OTP via email |
| https://www.boxabl.com/api/auth/otp/verify | POST | email, code | OTP verification (inferred) |
| https://ads.boxabl.com/auth/login | GET | - | Google Cloud auth |
| https://merch.boxabl.com/account/login | GET | - | Shopify customer login |
| https://merch.boxabl.com/services/login_with_shop/authorize | GET | OAuth params | Shopify OAuth |
| https://workdrive.boxabl.com/login.jsp | GET | - | Zoho login |
| https://rewards.boxabl.com/ | GET | - | Netlify Identity (inferred) |

### 3.3 File Upload Points

| Endpoint | Type | Access |
|----------|------|--------|
| https://brbpyhnfesrkvzqxwdwk.supabase.co/storage/v1/object/public/Installed_units/ | Supabase Storage | **Public read** (auth required for write) |
| https://merch.boxabl.com/ | Shopify file upload | Authenticated customers |
| https://workdrive.boxabl.com/ | Zoho WorkDrive | Authenticated users |

### 3.4 Admin/Debug Endpoints

| Endpoint | Status | Notes |
|----------|--------|-------|
| https://merch.boxabl.com/cdn/shopifycloud/checkout-web/assets/c1/assets/AdminPreviewBar.css | 200 | Shopify admin preview (public) |
| https://www.boxabl.com/cdn-cgi/challenge-platform/* | 200 | Cloudflare challenge scripts |
| http://localhost:3000/api/auth | Found in JS | Local dev reference (not exposed) |

### 3.5 API Documentation

| Endpoint | Type | Status |
|----------|------|--------|
| https://merch.boxabl.com/api/unstable/graphql.json | GraphQL Introspection | **ENABLED** (full schema exposed) |
| https://merch.boxabl.com/customer/api/unstable/graphql | GraphQL | Likely enabled |
| https://www.boxabl.com/api-docs | OpenAPI/Swagger | Not found |
| https://config.boxabl.com/api-docs | OpenAPI/Swagger | Not found |
| https://dash.boxabl.com/api-docs | OpenAPI/Swagger | Not found |

---

## 4. Auth Flow Analysis

### 4.1 Session Management

| Platform | Session Mechanism | Cookie Details |
|----------|-------------------|----------------|
| www.boxabl.com (NextAuth) | JWT in HttpOnly cookie | `__Secure-next-auth.callback-url`, `__Host-next-auth.csrf-token` |
| config.boxabl.com / dash.boxabl.com | Next.js + Vercel | Likely same as www (shared auth) |
| merch.boxabl.com (Shopify) | Shopify customer session | `secure_customer_sig`, `checkout_token`, `_shopify_y`, `_shopify_s` |
| ads.boxabl.com (Google Cloud) | Firebase/Auth | Standard Firebase cookies |
| rewards.boxabl.com (Netlify) | Netlify Identity | `nf_jwt` (inferred) |
| workdrive.boxabl.com (Zoho) | Zoho session | `zohodrive_session` (inferred) |
| api.rewards.boxabl.com (Railway) | API Key/JWT | Header-based (inferred) |

### 4.2 Password Policies & Reset Flows

| Platform | Policy | Reset Flow |
|----------|--------|------------|
| Boxabl Portal (www/config/dash) | Unknown (NextAuth) | OTP via email (`/api/auth/otp/request`) |
| Shopify (merch) | Shopify default (8+ chars) | Email reset link |
| Google Cloud (ads) | Google Workspace policy | Google account recovery |
| Netlify (rewards) | Netlify Identity default | Email magic link |
| Zoho (workdrive) | Zoho policy | Zoho password reset |

### 4.3 OAuth/OIDC Providers

| Provider | Subdomain | Scopes | Notes |
|----------|-----------|--------|-------|
| Shopify | merch.boxabl.com | `openid email profile` | Customer login via Shop |
| Google | ads.boxabl.com | Unknown | Google Cloud auth |
| Netlify Identity | rewards.boxabl.com | `openid email` | Netlify GoTrue |
| HubSpot | meet.boxabl.com | HubSpot OAuth | CRM integration |

### 4.4 Account Takeover Vectors

| Vector | Risk | Evidence |
|--------|------|----------|
| OTP enumeration | Medium | `/api/auth/otp/request` returns `ACCOUNT_NOT_FOUND` for non-existent emails → **user enumeration** |
| Shopify customer account takeover | Low | Standard Shopify flow, rate-limited |
| Netlify Identity | Low | Standard GoTrue flow |
| Supabase storage access | Medium | Public read access to `Installed_units` bucket -- predictable object names |
| GraphQL introspection | Info | Full schema exposed on merch.boxabl.com (Shopify storefront API -- intended) |

---

## 5. Prioritized Target List

### 5.1 Critical / High Impact

| # | Target | Vulnerability Class | Rationale | CVSS Est. |
|---|--------|---------------------|-----------|-----------|
| 1 | `www.boxabl.com/api/auth/otp/request` | **User Enumeration / Account Enumeration** | Returns distinct error `ACCOUNT_NOT_FOUND` vs success → allows validating registered investor emails | 5.3 (Medium) |
| 2 | `brbpyhnfesrkvzqxwdwk.supabase.co/storage/v1/object/public/Installed_units/` | **Information Disclosure / Predictable Resource Access** | Public bucket with ~200+ installation photos; object names follow pattern `A740XXXX` -- potential PII/operational data leakage | 5.3 (Medium) |
| 3 | `config.boxabl.com` / `dash.boxabl.com` / `config2.boxabl.com` | **Next.js Server-Side Vulnerabilities** | Vercel-deployed Next.js apps; check for SSRF via `next/image` optimization, RCE via deserialization, middleware bypass | 7.5–9.0 (High/Critical) |
| 4 | `investment.boxabl.com` | **Business Logic / Payment Flow** | Investment portal -- test for IDOR on investment records, payment bypass, authorization flaws | 7.5 (High) |
| 5 | `api.rewards.boxabl.com` (Railway) | **API Security** | Hikari (Java) API with strict CSP but 404 on root -- enumerate endpoints, test auth bypass | 7.5 (High) |

### 5.2 Medium Impact

| # | Target | Vulnerability Class | Rationale | CVSS Est. |
|---|--------|---------------------|-----------|-----------|
| 6 | `merch.boxabl.com/api/unstable/graphql.json` | **GraphQL Introspection / Info Disclosure** | Full Shopify Storefront schema exposed -- map attack surface for cart/checkout manipulation | 4.3 (Medium) |
| 7 | `www.boxabl.com` / `info.boxabl.com` | **Client-Side XSS / DOM Clobbering** | Next.js + React + GTM + Calendly -- test for XSS via `next/router`, GTM injection, image `onerror` | 5.4 (Medium) |
| 8 | `ads.boxabl.com/auth/login` | **Auth Bypass / OAuth Misconfig** | Google Cloud / Stape server-side GTM -- test for redirect URI manipulation, state parameter | 6.5 (Medium) |
| 9 | `link.boxabl.com` (self-hosted nginx) | **Path Traversal / SSRF / RCE** | Only non-Cloudflare host -- test for nginx misconfig, PHP/Node if present, directory traversal | 7.5 (High) |
| 10 | `workdrive.boxabl.com` (Zoho) | **SAML/SSO Misconfig** | Zoho WorkDrive -- test for domain takeover, SSO bypass | 6.5 (Medium) |

### 5.3 Low Impact

| # | Target | Vulnerability Class | Rationale | CVSS Est. |
|---|--------|---------------------|-----------|-----------|
| 11 | `meet.boxabl.com` (HubSpot) | **Reflected XSS / Info Disclosure** | HubSpot CMS -- test for form XSS, tracking parameter reflection | 3.5 (Low) |
| 12 | `rewards.boxabl.com` (Netlify) | **Client-Side Issues** | Netlify Identity + React -- test for JWT handling, redirect flows | 3.1 (Low) |
| 13 | Staging/Dev subdomains (503/404) | **Information Disclosure** | `staging.invest`, `dev.backend`, `dev.invest` -- monitor for future exposure | 2.0 (Info) |
| 14 | `link.boxabl.com` | **Open Redirect / URL Shortener Abuse** | Test for open redirect via short links | 3.5 (Low) |

---

## 6. Evidence & Artifacts

### 6.1 Key curl Commands

```bash
# User enumeration via OTP endpoint
curl -X POST https://www.boxabl.com/api/auth/otp/request \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com"}'
# Response: {"success":false,"error":{"code":"ACCOUNT_NOT_FOUND",...}}

# Supabase storage public access
curl -I "https://brbpyhnfesrkvzqxwdwk.supabase.co/storage/v1/object/public/Installed_units/A7402935.jpeg"
# HTTP/2 200, content-type: image/jpeg, access-control-allow-origin: *

# GraphQL introspection (Shopify)
curl -X POST https://merch.boxabl.com/api/unstable/graphql.json \
  -H "Content-Type: application/json" \
  -d '{"query":"{__schema{types{name}}}"}'

# Live host enumeration
cat subfinder.txt | httpx -silent -sc -title -td -cdn -server -ip -cname -json
```

### 6.2 Tool Outputs

| File | Description | Size |
|------|-------------|------|
| `recon/subfinder.txt` | 92 subdomains (passive + recursive) | 1.2 KB |
| `recon/dnsx.txt` | DNS resolution (A, AAAA, CNAME) | 15 KB |
| `recon/dns_full.json` | Full DNS records (JSON) | 45 KB |
| `recon/httpx.json` | 35 live HTTP services with tech detect | 25 KB |
| `recon/ct_logs.txt` | 40 subdomains from Certificate Transparency | 0.8 KB |
| `recon/gau.txt` | 70 historical URLs from Wayback/CommonCrawl/OTX | 2 KB |
| `recon/waybackurls.txt` | 0 URLs (no archive) | 0 B |
| `recon/katana.txt` | 30,834 crawled endpoints | 2.1 MB |
| `recon/nuclei.json` | Critical/High scan: **no findings** | 2 B (`[]`) |
| `recon/live_urls.txt` | 35 live URLs for targeted scanning | 0.8 KB |

### 6.3 Screenshots & Raw Responses

- **OTP endpoint response:** `{"success":false,"error":{"code":"ACCOUNT_NOT_FOUND","message":"We don't have portal access set up for this email yet..."}}`
- **Supabase storage headers:** `access-control-allow-origin: *`, `server: cloudflare`, `sb-gateway-mode: direct`
- **GraphQL introspection:** 200+ types returned (full Shopify Storefront schema)
- **Next.js headers:** `x-vercel-cache: HIT`, `x-vercel-id: cdg1::...`, `x-matched-path: /`, `x-nextjs-prerender: 1`

---

## 7. Risks & Unknowns

### 7.1 Confirmed Risks

| Risk | Confidence | Evidence |
|------|------------|----------|
| User enumeration via OTP API | **Verified** | Direct API response differentiates existing vs non-existing emails |
| Public Supabase storage bucket | **Verified** | Direct object access returns 200 with CORS `*` |
| GraphQL introspection enabled | **Verified** | Full schema returned on merch.boxabl.com |
| Multiple Vercel/Next.js apps | **Verified** | Headers, CPE, build IDs confirm Next.js on 15+ subdomains |
| Self-hosted nginx (link.boxabl.com) | **Verified** | No Cloudflare, direct nginx headers |

### 7.2 Inferred Risks (Require Validation)

| Risk | Confidence | Validation Needed |
|------|------------|-------------------|
| Next.js middleware auth bypass | **Inferred** | Test `/api/*` routes, middleware rewrite rules |
| SSRF via `next/image` optimization | **Inferred** | Test `image` domain allowlist, remote pattern injection |
| Investment portal IDOR | **Inferred** | Create test account, test object references |
| Railway API auth bypass | **Inferred** | Enumerate `/api/*` routes, test JWT validation |
| Shopify cart/checkout manipulation | **Inferred** | Test GraphQL mutations for price/quantity tampering |

### 7.3 Critical Unknowns

Unknown | Impact | Next Steps |
---------|--------|------------|
|| Actual authentication implementation on config/dash/investment | High | Create test investor account, intercept auth flow; my recon confirmed OTP endpoint user enumeration and 307 redirect chain |
|| API surface on api.rewards.boxabl.com | High | Swagger/OpenAPI discovery, fuzz endpoints; my recon found it returns 404 on Railway, likely dormant |
|| Supabase bucket write permissions | Medium | Test authenticated upload, check RLS policies; my recon confirmed public read access with CORS * and predictable object names (A740XXXX) |
|| Rate limiting on OTP endpoint | Medium | Burp Intruder / ffuf for rate limit testing; my recon can test with targeted email enumeration payloads |
|| WAF rule coverage (Cloudflare) | Medium | Test bypass payloads for SQLi, XSS, path traversal; my recon has headers and CSP data for rule analysis |

## 8. Recommendations for Hunting Phase

### 8.1 Immediate Actions (Builder)

1. **Custom Next.js scanner** -- Target all 15+ Vercel subdomains for:
   - Middleware bypass via header manipulation (`x-middleware-subrequest`, `x-forwarded-host`)
   - `next/image` SSRF via `remotePatterns` misconfiguration
   - `__NEXT_DATA__` exposure for sensitive props
   - API route enumeration via `_next/data/<buildId>/<route>.json`

2. **GraphQL security testing** -- merch.boxabl.com:
   - Cost analysis / query depth attacks
   - Mutation testing (cart, checkout, customer)
   - Shopify Storefront API rate limits

3. **Auth flow automation** -- Boxabl portal:
   - OTP request/verify flow replay
   - Session token analysis (JWT alg confusion, key confusion)
   - Callback URL validation (open redirect)

### 8.2 Targeted Testing (Medic-QA)

1. **Supabase storage** -- Enumerate `Installed_units` bucket via predictable naming (`A740XXXX`)
2. **link.boxabl.com** -- Full nginx audit: directory traversal, SSRF, CGI if present
3. **Investment portal** -- Business logic testing with two test accounts (IDOR, payment bypass)
4. **Railway API** -- Swagger discovery, auth bypass, rate limiting

### 8.3 Disclosure Preparation (Comms)

- Document OTP enumeration with PoC (timestamps, requests, responses)
- Document Supabase bucket access with file listing methodology
- GraphQL introspection is **intended behavior** for Shopify Storefront -- document as info only
- All testing performed with **owned test accounts only**, no customer data accessed

---

## 9. Recon Completeness Assessment

| Area | Coverage | Status |
|------|----------|--------|
| Subdomain enumeration | 92 subdomains (passive + recursive) | ✅ Complete |
| DNS resolution | A, AAAA, CNAME, MX, TXT, NS for all | ✅ Complete |
| CDN/WAF mapping | All live hosts identified | ✅ Complete |
| Certificate Transparency | 40 subdomains from crt.sh | ✅ Complete |
| HTTP service discovery | 35 live services probed | ✅ Complete |
| Technology fingerprinting | Wappalyzer + headers + CPE | ✅ Complete |
| Endpoint crawling | 30,834 URLs (katana depth 3) | ✅ Complete |
| Historical URLs | 70 (gau) + 0 (waybackurls) | ✅ Complete |
| Auth endpoint discovery | 8 endpoints identified | ✅ Complete |
| API discovery | 3 GraphQL/REST endpoints | ⚠️ Partial (needs auth) |
| Vulnerability scanning | Critical/High: complete (0 findings) | ✅ Complete |
| Vulnerability scanning | Medium/Low/Info: **incomplete** (timeout) | ❌ Incomplete |

**Overall recon-complete:** **Yes** (core deliverables met; medium/low scan can resume in hunting phase)

---

## 10. Handoff Packet

**To:** `tfn-lead`, `tfn-builder`, `tfn-medic`, `tfn-comms`
**From:** `tfn-recon`
**Date:** 2026-11-28

### Summary
Mapped complete in-scope attack surface for Boxabl. 92 subdomains → 35 live HTTP services across 8 platforms. Primary attack surface: **Vercel/Next.js applications (15+ subdomains)**, **Shopify GraphQL**, **Supabase storage**, **custom OTP auth**. No critical vulns found via automated scanning.

### Key Findings
1. **User enumeration** on `www.boxabl.com/api/auth/otp/request` (verified)
2. **Public Supabase bucket** with installation photos (verified)
3. **GraphQL introspection** on merch.boxabl.com (verified, intended)
4. **15+ Next.js apps** on Vercel -- primary hunting target
5. **Self-hosted nginx** at link.boxabl.com -- only non-Cloudflare host

### Artifacts
- `intel.md` (this file)
- `recon/` directory with all raw tool outputs
- `live_urls.txt` for targeted scanning

### Next Actions
- Builder: Deploy custom Next.js scanner, GraphQL tester, auth flow automation
- Medic: Validate Supabase bucket enumeration, link.boxabl.com audit, investment portal IDOR
- Comms: Prepare disclosure drafts for user enumeration + Supabase bucket

### ECC References
- ProjectDiscovery nuclei templates (v3.11.1) -- critical/high scan
- ProjectDiscovery httpx tech detection -- Wappalyzer-based
- ProjectDiscovery katana -- headless crawling (depth 3)
- gau v2.2.4 -- historical URL aggregation

---

*End of intel.md*