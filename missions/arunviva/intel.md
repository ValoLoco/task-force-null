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
