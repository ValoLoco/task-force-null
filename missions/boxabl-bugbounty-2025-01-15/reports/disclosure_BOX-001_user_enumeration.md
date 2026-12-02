# Disclosure Report: BOX-001 -- User Enumeration via OTP API

**Report Type:** User Enumeration / Account Enumeration
**Severity:** Medium
**CVSS 3.1 Score:** 5.3
**CVSS Vector:** CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:L

---

## Affected Product/Endpoint
- **Product:** Boxabl Customer Portal / Investor Portal
- **Endpoint:** `https://www.boxabl.com/api/auth/otp/request`

---

## Description
The OTP request endpoint at `https://www.boxabl.com/api/auth/otp/request` returns distinct error responses depending on whether the submitted email corresponds to an existing account. When an email does not exist in the system, the API returns an `ACCOUNT_NOT_FOUND` error code. This difference allows an attacker to enumerate valid investor/employee emails by observing the error type, enabling targeted phishing and credential stuffing attacks.

---

## Steps to Reproduce
1. Submit an email address that is known NOT to be associated with Boxabl (e.g., `test-nonexistent@example.com`) via a POST request to the OTP endpoint.
2. Submit an email address that IS associated with Boxabl (requires prior knowledge or guessing from public sources).
3. Compare the JSON error codes in the responses -- `ACCOUNT_NOT_FOUND` indicates a non-existent email, while a success path indicates a registered email.

---

## Proof of Concept

### Request 1 -- Non-existent email (ACCOUNT_NOT_FOUND):
```bash
curl -X POST https://www.boxabl.com/api/auth/otp/request \
  -H "Content-Type: application/json" \
  -d '{"email":"test-nonexistent@example.com"}'
```

**Expected Response:**
```json
{
  "success": false,
  "error": {
    "code": "ACCOUNT_NOT_FOUND",
    "message": "We don't have portal access set up for this email yet..."
  }
}
```

### Request 2 -- Existing email (success path):
```bash
curl -X POST https://www.boxabl.com/api/auth/otp/request \
  -H "Content-Type: application/json" \
  -d '{"email":"known-investor@boxabl.com"}'
```

**Expected Response:**
```json
{
  "success": true,
  "data": {
    "otp": "...",
    "expires": "..."
  }
}
```

**Differentiation:** The presence/absence of `error.code: "ACCOUNT_NOT_FOUND"` confirms whether the email is registered in the system.

---

## Impact Analysis
- **Business Impact:** Validating registered investor emails enables targeted phishing campaigns, credential stuffing attacks, and social engineering. Investor email lists could be compiled and sold or used for targeted disinformation.
- **Technical Impact:** The API differentiates between existing and non-existing accounts via error codes, which is a classic user enumeration vector. No authentication is required to perform this enumeration.
- **Severity Justification:** Medium -- while it does not directly compromise accounts, it facilitates reconnaissance that can lead to more severe attacks, particularly against an investor-facing platform.

---

## Suggested Remediation
1. **Genericize error messages:** Return the same generic response regardless of whether the email exists or not. Example: `"If an account exists, an OTP has been sent to that email address."`
2. **Implement rate limiting:** Restrict OTP request frequency per IP and per email address to prevent automated enumeration.
3. **Add CAPTCHA:** Introduce reCAPTCHA or similar challenge for OTP request endpoints.
4. **Timing padding:** Ensure consistent response timing regardless of email existence to prevent timing-based enumeration.

---

## Disclosure Timeline Request
- **Requester:** Security researcher
- **Preferred Window:** 90 days standard disclosure
- **Rationale:** Allows Boxabl time to implement generic error messaging, rate limiting, and CAPTCHA controls across all affected endpoints.
- **Contact:** tfn-comms (Task Force Null comms operator)

---

## Researcher Info
- **Handle:** Task Force Null / tfn-comms
- **Reporting Email:** bugs@boxabl.com (per Boxabl bug bounty policy)
- **Date of Discovery:** 2026-11-28
- **Verification Status:** Recon verified -- awaiting Medic-QA rate limit confirmation

---

**Note:** This draft is pending Medic-QA verification of rate limit thresholds and enumeration scalability. Finalization will occur after Medic-QA completes their validation.