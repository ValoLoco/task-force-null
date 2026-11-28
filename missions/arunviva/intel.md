# Intel

Read-only recon by Task Force Null Command on 2026-11-28 (Europe/Madrid). Sources: buenatura.org homepage, one HTTP GET per site, GitHub read-only metadata (no file contents read), /workspace/second-brain. Nothing was posted, deployed or changed.

## Assets

| Asset | Value | Source and detail | Confidence |
|-------|-------|-------------------|------------|
| Site | https://arunviva.com | Card 09, Live, ARUN Conscious Touch in Caceres and Nazare. HTTP 200 verified 2026-11-28. | verified |
| Sidebar section | section-mx0796qb-5 | Val0x created it; id supplied by Command (t10u) | verified |
| Card | 09 on https://buenatura.org | buenatura.org homepage, read 2026-11-28 | verified |
| Channels | WhatsApp button only on the card | portfolio board, site HTML, second brain | mixed, see unknowns |
| Second-brain folder | wiki/projects/arunviva | wiki/projects/arunviva/ exists (overview, offer, economics, go-to-market, decisions, research). Status selling, personal-time, 18/30. | verified |
| Repo | ValoLoco/bue-arunviva | private, default main, last push 2026-10-21, 0 open issues or PRs | verified (GitHub read-only) |

## Verified Findings

| ID | Finding | Source | Confidence |
|----|---------|--------|------------|
| F-1 | HTTP: 200 (0.43 s, one GET) | curl, 2026-11-28 | verified |
| F-2 | TLS: valid to 2027-01-26 | openssl, 2026-11-28 | verified |
| F-3 | SEO and files: meta description present; robots.txt 200, sitemap.xml 200, favicon.ico 200 (status codes only) | curl, 2026-11-28 | verified (status codes only; a 200 on robots or sitemap was not checked for real content) |
| F-4 | Scope: Solo in-person ARUN Conscious Touch practice run by Val0x (Caceres, Nazare). Delivery is his personal time; the task force only keeps the site healthy and drafts. It never contacts clients or takes bookings. | second brain, buenatura.org | inferred from sources |

## Known Flags

| ID | Flag | Relevance |
|----|------|-----------|
| K-1 | Prices and booking details live in second-brain wiki/projects/arunviva/offer.md; verify against the live site before quoting. | Read before any work |

## Unverified (do not treat as fact)

- U-1: Booking and payment flow state; not exercised.
- U-2: Current prices (second brain 2026-11-04 only).
- U-3: WhatsApp link target.

## Staffing

Lead: ArunViva Lead. Operators: ArunViva Recon, Builder, Medic QA, Comms. Standing weekly Monday 09:00 Europe/Madrid website review is created by the lead and reports to Command in Portfolio TOC.

## Recon Pass 1 (ArunViva Recon, 2026-11-28 12:31 CET, assigned by ArunViva Lead)

Method: unauthenticated curl GETs, no forms submitted, no links clicked through to WhatsApp, no contact made. Phone numbers masked to last 4 digits.

### U-3 WhatsApp link target: verified (site side)

- Source: https://arunviva.com/ (SPA) bundle https://arunviva.com/assets/index-Qj2rKuIm.js (843,639 bytes), fetched 2026-11-28 12:31 CET.
- Excerpts (masked): `,pw="XXXX7802"`; links built as `https://wa.me/${pw}` and `https://wa.me/${pw}?text=${encodeURIComponent(...)}`; helper `m3=(t,e)=>\`https://wa.me/${(t??"").replace(/\D/g,"")}?text=${encodeURIComponent(e)}\``.
- FAQ copy in the same bundle names the same number in plain text: "contact us via WhatsApp at +34 ... 7802". Spanish (+34) number, last 4 digits 7802, consistent with `pw`.
- WhatsApp CTAs found in copy: "Start the Monthly Plan on WhatsApp", "Ask about availability", "Refer a friend on WhatsApp", lead-magnet "Check WhatsApp - Valentin will send you the guide", "Pre-session check-in on WhatsApp".
- Confidence: verified that site links target wa.me with a +34 number ending 7802. Not verified: that this number is Val0x's active WhatsApp (would require contact; out of scope).
- Contradiction flag (C-1): the Assets row says "WhatsApp button only on the card". Card 09 on https://buenatura.org (static HTML and all 10 JS assets, fetched 2026-11-28 12:32 CET) has no wa.me or "whatsapp" string; the card only links to https://arunviva.com ("Visit"). WhatsApp lives on arunviva.com itself, in multiple CTAs. Recommend correcting the Assets and Scope rows. Confidence: verified.

### F-3 robots.txt and sitemap.xml content: verified

- https://arunviva.com/robots.txt: HTTP/2 200, text/plain, 384 bytes. Real content: `User-agent: *` `Allow: /` `Crawl-delay: 1`; explicit `Allow: /` for GPTBot, ChatGPT-User, Google-Extended, Anthropic-ai, CCBot, PerplexityBot; Crawl-delay 1 for Googlebot and Bingbot; `Sitemap: https://arunviva.com/sitemap.xml`.
- https://arunviva.com/sitemap.xml: HTTP/2 200, application/xml, 6,397 bytes, valid urlset with xhtml hreflang alternates (en, es, x-default). 14 URLs: /en, /es, /{en,es}/terms-of-service, /{en,es}/privacy-policy, /{en,es}/partners, /{en,es}/monthly-plan, /{en,es}/referral, /en/5-practices, /es/5-practicas. lastmod 2026-06-19 on the entries read.
- Notes (inferred, not checked): lastmod 2026-06-19 predates the last repo push (2026-10-21), so it may be stale; the sitemap URLs were not each fetched for 200 status. Root https://arunviva.com/ is not itself a sitemap entry (only /en and /es).
- Confidence: verified (content), open (per-URL status, lastmod freshness).

## Lead Baseline Review (ArunViva Lead, 2026-11-28 12:35 CET)

First full read-only baseline of the live site and ValoLoco/bue-arunviva. Nothing was posted, deployed, merged, pushed, or edited on the site or repo. Robots/sitemap content and the WhatsApp link target were left to Recon (see Pass 1 above). Session-start files were all present; no mission stubs were created. Model router: tier 2, rules_unsure; ran on local Grok Bot (live curl and GitHub connector).

### Site health

- HTTPS apex https://arunviva.com/ : HTTP/2 200, 0.09 s, 4,368 bytes, no redirect. https://www.arunviva.com/ also 200 with no redirect to apex (duplicate host). HSTS present.
- TLS (openssl, Europe/Madrid): apex valid 28 Oct 2026 03:49 to 26 Jan 2027 04:49, CN/SAN arunviva.com, issuer Google Trust Services WE1, TLS 1.3. www has its own cert, valid to 26 Jan 2027 22:04, SAN www.arunviva.com only. Verification OK.
- Plain HTTP (port 80) returned 500 from Server: Pingora, empty body, in about 0.003 s. Not treated as a production fact: this box egresses via 198.18.0.1 and the failure may be local. Unverified.
- Title on `/`: "ArunViva - ARUN Conscious Touch in Cáceres and Nazaré". Meta description present (129 chars). Open Graph and Twitter tags present (title, description, image, type, url, locale, site_name, twitter:card=summary_large_image). Canonical is missing on `/`. `/en` and `/es` are prerendered with their own titles, descriptions, og:url, and canonicals (`https://arunviva.com/en`, `https://arunviva.com/es`). Title text differs between `/` and `/en`.
- Favicon: `/favicon.ico` 200 (1,150 bytes). Icon and apple-touch-icon link tags point at `/lovable-uploads/arun-viva-logo.png` (200, 449,144 bytes, also used as og:image). `/favicon.svg` and `/apple-touch-icon.png` are 404 and are not referenced by the HTML.
- robots.txt 200 and sitemap.xml 200 (status only; content in Recon Pass 1). All 14 sitemap paths listed by Recon were fetched here and returned 200, which closes the per-URL status gap in F-3.
- Live JS: `/assets/index-Qj2rKuIm.js` 200, 843,639 bytes. CSS 200. HTML `data-commit-sha` is b567d6d872a4c1f06f65c98254a7daaea1a91514, matching repo main.
- WhatsApp button presence: confirmed in the bundle (floating "Chat on WhatsApp" plus multiple CTAs). Target not checked here (Recon U-3).
- Broken links: no broken internal links among prerendered EN/ES routes. `/es/5-practices` is not a real slug (falls through to the default shell); the Spanish guide is `/es/5-practicas`. External: Unsplash images 200, HubSpot form and meetings embed 200, https://www.buenatura.org 200. https://lovable.dev returned 403 to this client (likely bot or WAF; not confirmed as a user-facing break).
- Content vs second brain / offer.md: prices match (single €100, welcome €80 for new clients, 3-pack €270, monthly plan €320 for four sessions, travel supplement, 24-hour cancel, same-day may cost 50%, Presence Guarantee, referral 25% off, no Stripe). U-2 can be treated as verified as of this date. New vs offer.md: terms copy now says "We accept cash, bank transfer, and Bitcoin". Still present and unchanged from the 2026-11-04 review: "15+ years" / "over 15 years" vs "certified since 2012" (2012 to Nov 2026 is about 14 years); four Unsplash stock portrait URLs next to testimonials; "ArunViva KPI Dashboard" with Month 12 target €14,000 / 66 sessions, "€105K" "Projected annual revenue (90% margin)" ships in the public JS; no Impressum or aviso legal string in the bundle; footer still says "Brand & Concept by BUENATURA".

### Repo health (ValoLoco/bue-arunviva, read-only)

- Private, default branch main, language TypeScript, Lovable app. Last push 21 Oct 2026 11:35 Europe/Madrid, SHA b567d6d872a4c1f06f65c98254a7daaea1a91514, message "Tried to fix testimonial photos" (lovable-dev bot, co-authored by ValoLoco).
- Open issues: 0. Open PRs: 0. GitHub Actions: 0 workflows, 0 runs on main (no CI). Commit list has 37 pages of 10 (about 370 commits), unchanged in scale from 2026-11-04.
- Secrets scan: filenames only, values not read. One hit: `.env` at the repo root (350 bytes, dotenv file). It is not listed in `.gitignore`. No other env, pem, key, or credentials-named files in the 241-path tree. File contents were not opened. The 2026-11-04 second-brain correction still stands until a later review is authorized to inspect key names only.

### Ranked improvement proposals (max 3)

1. Replace or remove Unsplash stock faces next to testimonials. Evidence: four portrait Unsplash URLs still in the live bundle; last main commit tried and did not finish this. Trust and EU unfair-practices risk if stock faces sit beside named reviews. Effort: low if the photos are removed; medium if replaced with consented real photos (needs Val0x). Risk: low for a removal; the current risk is leaving them.
2. Add an owner-identification / legal notice page. Evidence: zero Impressum or "aviso legal" hits in the live bundle; Privacy and Terms exist and return 200; `/impressum` and `/aviso-legal` fall through to the default shell. Flagged 2026-11-04 and still open. Effort: low-medium once Val0x supplies legal identity data; blocked until then. Risk: low if the facts are correct; a wrong identity line would be worse than waiting.
3. Keep the KPI dashboard out of the public JS bundle. Evidence: the public chunk still contains "ArunViva KPI Dashboard", Month 12 target 14e3 / 66 sessions, "€14,000", "€105K", and "Projected annual revenue (90% margin)". Same finding as 2026-11-04. Effort: medium (code-split behind auth). Risk: medium only if login routing regresses; otherwise a contained refactor.

Lesser note (not ranked): apex `/` has no canonical, www and apex both 200 with no host redirect, and `/` vs `/en` titles differ. Recon also found sitemap lastmod 2026-06-19 may be stale, and C-1 (WhatsApp is on the site, not on card 09).

### Decisions needed from Val0x (still open)

- Are the testimonials from real clients, and may stock photos be removed or replaced?
- Autonomo registration, tax ID, and liability insurance (needed before a legal notice can be accurate).
- Confirm current payment methods (live terms now list cash, bank transfer, and Bitcoin).
- Confirm the "Brand & Concept by BUENATURA" line.
- Accept Recon C-1 and correct the Assets / Scope wording: WhatsApp is on arunviva.com, not on the buenatura.org card.
