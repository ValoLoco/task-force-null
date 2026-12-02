#!/usr/bin/env python3
"""
GraphQL Security Tester -- SpaceX/Starlink
Targets: GraphQL endpoints on api.spacex.com, api.starlink.com, etc.
Capabilities: Query cost analysis, depth limiting bypass, mutation testing,
batch query testing for DoS, introspection-based attack surface mapping
Output: Findings with PoC queries/mutations
"""

import json
import sys
import time
import subprocess
from pathlib import Path

# Potential GraphQL endpoints for SpaceX/Starlink
GRAPHQL_ENDPOINTS = [
    "https://api.spacex.com/graphql",
    "https://api.starlink.com/graphql",
    "https://www.spacex.com/api/graphql",
    "https://www.starlink.com/api/graphql",
    "https://account.starlink.com/graphql",
    "https://api.spacex.com/api/graphql",
    "https://api.starlink.com/api/graphql",
]

# Depth-limited queries for cost analysis
DEPTH_QUERIES = [
    {"query": "{ __typename }", "description": "depth 1"},
    {"query": "{ __typename { __typename } }", "description": "depth 2"},
    {"query": "{ __typename { __typename { __typename } } }", "description": "depth 3"},
    {"query": "{ __typename { __typename { __typename { __typename } } } }", "description": "depth 4"},
    {"query": "{ __typename { __typename { __typename { __typename { __typename } } } } }", "description": "depth 5"},
]

# Introspection queries for attack surface mapping
INTROSPECTION_QUERIES = [
    {"query": "{ __schema { types { name kind description fields { name type { name kind ofType } } } } }", "description": "full schema introspection"},
    {"query": "{ __schema { queryType { name } mutationType { name } subscriptionType { name } } }", "description": "root types"},
    {"query": "{ __schema { directives { name description locations args { name type { name kind ofType } } } } }", "description": "directives"},
]

# Mutation test queries - SpaceX/Starlink specific patterns
MUTATION_TEST_QUERIES = [
    # Auth/account mutations
    'mutation { login(input: { email: "test@test.com", password: "test" }) { token user { id email } errors { message } } }',
    'mutation { register(input: { email: "test@test.com", password: "test123" }) { token user { id email } errors { message } } }',
    'mutation { requestOtp(input: { email: "test@test.com" }) { success errors { message } } }',
    'mutation { verifyOtp(input: { email: "test@test.com", code: "123456" }) { token errors { message } } }',
    
    # Account management
    'mutation { updateProfile(input: { email: "new@test.com" }) { user { id email } errors { message } } }',
    'mutation { changePassword(input: { current: "old", new: "new123" }) { success errors { message } } }',
    
    # Billing/payment mutations
    'mutation { createSubscription(input: { planId: "starlink-residential", paymentMethodId: "pm_fake" }) { subscription { id status } errors { message } } }',
    'mutation { updatePaymentMethod(input: { paymentMethodId: "pm_fake" }) { success errors { message } } }',
    'mutation { cancelSubscription(input: { subscriptionId: "sub_fake" }) { success errors { message } } }',
    
    # Service/Dish management
    'mutation { activateDish(input: { dishSerial: "DISH_FAKE", kitSerial: "KIT_FAKE" }) { success dish { id status } errors { message } } }',
    'mutation { updateDishSettings(input: { dishId: "dish_fake", settings: { wifi: { ssid: "test" } } }) { success errors { message } } }',
    'mutation { createServiceTicket(input: { subject: "Test", description: "Test ticket" }) { ticket { id status } errors { message } } }',
    
    # Admin/privileged mutations (vertical escalation test)
    'mutation { adminGetUsers(input: { limit: 10 }) { users { id email role } } }',
    'mutation { adminUpdateUser(input: { userId: "user_fake", role: "admin" }) { success errors { message } } }',
]

# Batch queries for DoS testing
BATCH_QUERIES = [
    json.dumps({"query": "{ id } { id } { id } { id } { id } { id } { id } { id } { id } { id }"}),
    json.dumps({"query": "mutation { requestOtp(input: { email: \"test@test.com\" }) { success } }"}),
]

# Rate limit testing payloads
RATE_LIMIT_PAYLOADS = [
    "{ __typename }",
    '"{ __typename }"',
    '"{ __typename }"',
]


def fetch_graphql(query, url):
    """Send GraphQL request and return response."""
    try:
        payload = json.dumps({"query": query})
        cmd = [
            "curl", "-s", "-k", "-m", "15", "-X", "POST",
            "-H", "Content-Type: application/json",
            "-d", payload, url
        ]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
        return result.stdout, result.stderr, result.returncode
    except Exception as e:
        return "", str(e), -1


def safe_json_loads(text):
    """Safely parse JSON, return empty dict on failure."""
    try:
        return json.loads(text) if text else {}
    except Exception:
        return {}


def test_endpoint(url):
    """Test a single GraphQL endpoint."""
    print(f"[-graphql] Testing endpoint: {url}", flush=True)
    findings = {
        "endpoint": url,
        "cost_analysis": {},
        "introspection": {},
        "mutations": {},
        "batch_dos": {},
        "rate_limits": {},
        "poqs": [],
        "cvss_estimate": "0.0",
        "timestamp": time.time(),
    }
    
    # First check if endpoint exists
    stdout, stderr, rc = fetch_graphql("{ __typename }", url)
    if rc != 0:
        findings["error"] = f"Endpoint unreachable: rc={rc}, stderr={stderr[:200]}"
        return findings
    
    findings["accessible"] = True
    print(f"[-graphql] Endpoint accessible: {url}", flush=True)
    
    # Test introspection
    for iq in INTROSPECTION_QUERIES:
        stdout, stderr, rc = fetch_graphql(iq["query"], url)
        if rc == 0:
            data = safe_json_loads(stdout)
            findings["introspection"][iq["description"]] = {
                "status": rc,
                "errors": data.get("errors", [])[:3] if data.get("errors") else [],
                "data_returned": "data" in data,
                "response_size": len(stdout),
            }
            if "data" in data and data["data"]:
                findings["schema_available"] = True
        else:
            findings["introspection"][iq["description"]] = {
                "status": rc,
                "errors": [],
                "data_returned": False,
                "response_size": len(stdout) if stdout else 0,
            }
        time.sleep(0.5)
    
    # Test query cost analysis / depth limiting
    for dq in DEPTH_QUERIES:
        stdout, stderr, rc = fetch_graphql(dq["query"], url)
        if rc == 0:
            data = safe_json_loads(stdout)
            errors = data.get("errors", [])
            has_complexity = "COST" in str(stdout).upper() or "DEPTH" in str(stdout).upper() or "COMPLEXITY" in str(stdout).upper()
            findings["cost_analysis"][dq["description"]] = {
                "status": rc,
                "errors": errors[:3] if errors else [],
                "complexity_enforced": has_complexity,
                "response_size": len(stdout),
            }
        else:
            findings["cost_analysis"][dq["description"]] = {
                "status": rc,
                "errors": [],
                "complexity_enforced": False,
                "response_size": len(stdout) if stdout else 0,
            }
        time.sleep(0.5)
    
    # Test mutation operations
    for mq in MUTATION_TEST_QUERIES:
        stdout, stderr, rc = fetch_graphql(mq, url)
        if rc == 0:
            data = safe_json_loads(stdout)
            poq = {
                "type": "mutation",
                "query": mq[:200],
                "status": rc,
                "errors": data.get("errors", [])[:3] if data.get("errors") else [],
                "data_returned": "data" in data,
            }
            findings["poqs"].append(poq)
            findings["mutations"][mq[:50]] = poq
        else:
            poq = {
                "type": "mutation",
                "query": mq[:200],
                "status": rc,
                "errors": [],
                "data_returned": False,
            }
            findings["poqs"].append(poq)
            findings["mutations"][mq[:50]] = poq
        time.sleep(0.5)
    
    # Test batch queries for DoS
    for bq in BATCH_QUERIES:
        stdout, stderr, rc = fetch_graphql(bq, url)
        if rc == 0:
            data = safe_json_loads(stdout)
            findings["batch_dos"][bq[:50]] = {
                "status": rc,
                "errors": data.get("errors", [])[:3] if data.get("errors") else [],
                "response_size": len(stdout),
            }
        else:
            findings["batch_dos"][bq[:50]] = {
                "status": rc,
                "errors": [],
                "response_size": len(stdout) if stdout else 0,
            }
        time.sleep(0.5)
    
    # Rate limit testing
    for rl in RATE_LIMIT_PAYLOADS:
        stdout, stderr, rc = fetch_graphql(rl, url)
        if rc == 0:
            findings["rate_limits"][f"payload_{len(rl)}"] = {
                "status": rc,
                "response_size": len(stdout),
            }
        else:
            findings["rate_limits"][f"payload_{len(rl)}"] = {
                "status": rc,
                "response_size": len(stdout) if stdout else 0,
            }
        time.sleep(0.5)
    
    # CVSS estimate
    findings["cvss_estimate"] = calculate_cvss_graphql(findings)
    
    return findings


def calculate_cvss_graphql(findings):
    """Estimate CVSS for GraphQL findings."""
    score = 0.0
    
    # Full introspection available
    if findings.get("schema_available"):
        score += 3.0
    
    # No depth limiting
    cost = findings.get("cost_analysis", {})
    for k, v in cost.items():
        if v.get("complexity_enforced") is False and v.get("status") == 0:
            score += 4.0
            break
    
    # Mutations accessible without auth
    mutations = findings.get("mutations", {})
    for k, v in mutations.items():
        if v.get("data_returned") and v.get("status") == 0:
            score += 5.0
            break
    
    # Batch DoS potential
    batch = findings.get("batch_dos", {})
    for k, v in batch.items():
        if v.get("status") == 0 and v.get("response_size", 0) > 1000:
            score += 3.0
            break
    
    return round(min(score, 10.0), 1)


def main():
    """Main entry point."""
    all_results = {}
    
    for endpoint in GRAPHQL_ENDPOINTS:
        result = test_endpoint(endpoint)
        all_results[endpoint] = result
        
        # If we found a working endpoint, focus on it
        if result.get("accessible"):
            print(f"[-graphql] Found working GraphQL endpoint: {endpoint}", flush=True)
    
    # Write JSON report
    report_path = Path("/home/chato/chato-desk/second-brain/task-force-null/missions/spacex-bugbounty-2025-11-29/tools/results/graphql-spacex-report.json")
    with open(report_path, "w") as f:
        json.dump(all_results, f, indent=2)
    
    print(f"\n[-graphql] GraphQL testing complete. Report written to: {report_path}", flush=True)
    for endpoint, findings in all_results.items():
        cvss = findings.get("cvss_estimate", "0.0")
        accessible = findings.get("accessible", False)
        print(f"  {endpoint}: accessible={accessible}, CVSS={cvss}")


if __name__ == "__main__":
    main()