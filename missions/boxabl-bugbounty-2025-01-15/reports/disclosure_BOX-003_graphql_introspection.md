# Disclosure Report: BOX-003 -- GraphQL Introspection (Informational)

**Report Type:** Informational / Intended Behavior
**Severity:** Info (Not a Vulnerability)
**CVSS 3.1 Score:** 0.0
**CVSS Vector:** N/A (intended design for public API consumption)

---

## Affected Product/Endpoint
- **Product:** Boxabl Shopify Storefront
- **Endpoint:** `https://merch.boxabl.com/api/unstable/graphql.json`

---

## Description
GraphQL introspection is enabled at `https://merch.boxabl.com/api/unstable/graphql.json`. This is **intended behavior** for the Shopify Storefront API, designed to expose the full schema to public API consumers. The Shopify Storefront API requires introspection to be enabled for third-party applications and storefront tools to query product data, collections, and checkout information.

This finding is documented for completeness in the attack surface mapping. No vulnerability exists -- the exposure is by design per Shopify's API architecture.

---

## Steps to Reproduce
1. Send a POST request to `https://merch.boxabl.com/api/unstable/graphql.json` with an introspection query.
2. Receive the full GraphQL schema response.

---

## Proof of Concept

### Introspection query:
```bash
curl -X POST https://merch.boxabl.com/api/unstable/graphql.json \
  -H "Content-Type: application/json" \
  -d '{"query":"{__schema{types{name}}}"}'
```

**Expected Response:** 200 OK with full Shopify Storefront schema types returned (200+ types including Query, Product, Collection, Checkout, etc.).

**Sample excerpt:**
```json
{
  "data": {
    "__schema": {
      "types": [
        {"name": "Query"},
        {"name": "Product"},
        {"name": "Collection"},
        {"name": "Checkout"},
        {"name": "Cart"},
        ...
      ]
    }
  }
}
```

---

## Impact Analysis
- **Business Impact:** None. This is intended API behavior for Shopify Storefront. Third-party tools and custom storefronts rely on introspection to build UI components and query data.
- **Technical Impact:** Full schema exposure allows discovery of all available queries and mutations, which aids in understanding the API surface but does not constitute a vulnerability.
- **Severity Justification:** Info (0.0) -- The GraphQL introspection endpoint is functioning exactly as designed for a public Shopify Storefront API. No flaw or misconfiguration exists.

---

## Suggested Remediation
**No remediation needed.** This is intended behavior for the Shopify Storefront API. If Boxabl wishes to restrict introspection, they would need to:
- Use Apollo Federation or GraphQL gateway with introspection disabled
- Configure Shopify Storefront API settings via the Shopify admin (if available)
- Implement a custom GraphQL wrapper that strips introspection types

However, disabling introspection may break legitimate third-party tools and storefront functionality that depend on it.

---

## Disclosure Timeline Request
- **Requester:** Security researcher
- **Preferred Window:** N/A -- informational only, no action required
- **Rationale:** Documentation for completeness; no remediation or fix cycle required.
- **Contact:** tfn-comms (Task Force Null comms operator) -- for records only

---

## Researcher Info
- **Handle:** Task Force Null / tfn-comms
- **Reporting Email:** bugs@boxabl.com (per Boxabl bug bounty policy)
- **Date of Discovery:** 2026-11-28
- **Verification Status:** Recon verified

---

## Additional Context
- **Shopify Storefront API** introspection is by design for public API consumers
- Enables third-party apps, custom storefronts, and tooling to discover available queries/mutations
- Similar introspection is enabled on `https://merch.boxabl.com/customer/api/unstable/graphql` (customer endpoint)
- This documentation is included for completeness in the Boxabl attack surface map
- No customer data is exposed beyond publicly available product/catalog information

---

**Note:** This is an informational note only. No disclosure action or remediation cycle is required. Included for completeness in the overall Boxabl attack surface and disclosure report set.