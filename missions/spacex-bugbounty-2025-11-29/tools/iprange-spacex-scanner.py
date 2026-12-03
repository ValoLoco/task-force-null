#!/usr/bin/env python3
"""
IP Range Service Discovery -- SpaceX/Starlink
Targets: 17 in-scope IPv4 CIDRs + 1 IPv6 CIDR
Capabilities: Service enumeration on non-standard ports,
Management interfaces (SSH, RDP, web panels),
Exposed dashboards, monitoring, metrics,
Starlink ground station / gateway interfaces
Output: Structured JSON with discovered services
"""

import json
import sys
import time
import subprocess
import ipaddress
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

# In-scope IPv4 CIDRs from scope
IN_SCOPE_IPV4 = [
    "4.7.106.0/28",
    "4.34.86.130/31",
    "4.34.86.132/31",
    "4.34.86.134/32",
    "63.208.93.16/29",
    "66.9.191.192/28",
    "135.129.252.112/31",
    "135.129.254.0/24",
    "164.152.165.0/24",
    "192.31.242.0/23",
    "199.175.188.0/24",
    "206.214.224.139/32",
    "206.214.224.233/32",
    "206.214.229.128/27",
    "206.214.229.4/30",
    "206.214.239.8/30",
]

# In-scope IPv6 CIDR
IN_SCOPE_IPV6 = [
    "2620:134:b000::/40",
]

# Excluded IPv4 CIDRs
EXCLUDED_IPV4 = [
    "66.9.188.0/24",
    "66.9.189.0/24",
    "66.9.190.0/24",
    "74.245.192.0/19",
    "75.78.128.0/17",
    "179.65.224.0/21",
    "192.31.242.107/32",
    "192.31.242.108/32",
    "192.31.242.109/32",
    "192.31.242.111/32",
    "192.31.242.112/32",
    "192.31.242.113/32",
    "192.31.242.115/32",
    "192.31.242.116/32",
    "192.31.242.120/32",
    "206.214.228.0/22",
    "216.255.176.0/20",
]

# Excluded IPv6 CIDRs
EXCLUDED_IPV6 = [
    "2605:59c7:9000::/36",
    "2606:ee40:4000::34",
    "2606:ee40:8000::35",
]

# Ports to scan - focus on management, monitoring, and Starlink-specific ports (reduced set for speed)
TARGET_PORTS = {
    # Standard management
    22: "ssh",
    23: "telnet",
    3389: "rdp",
    5900: "vnc",
    
    # Web panels / dashboards
    80: "http",
    443: "https",
    8080: "http-alt",
    8443: "https-alt",
    8000: "http-dev",
    9000: "portainer",
    9090: "cockpit",
    9443: "cockpit-ssl",
    
    # Monitoring / metrics
    9090: "prometheus",
    9100: "node-exporter",
    9200: "elasticsearch",
    3000: "grafana",
    
    # Database / cache
    3306: "mysql",
    5432: "postgresql",
    6379: "redis",
    27017: "mongodb",
    
    # Kubernetes / container
    6443: "k8s-api",
    10250: "kubelet",
    2379: "etcd",
    
    # Starlink / satellite specific
    8081: "starlink-gateway",
    8083: "starlink-telemetry",
    8084: "starlink-config",
    9201: "starlink-metrics",
    9202: "starlink-health",
    10001: "starlink-mgmt",
    
    # Industrial / SCADA (ground stations)
    502: "modbus",
    102: "s7comm",
    44818: "ethernet-ip",
    20000: "dnp3",
}

# Service detection patterns
SERVICE_PATTERNS = {
    "ssh": [b"SSH-", b"OpenSSH"],
    "http": [b"HTTP/", b"Server:", b"<html", b"<title"],
    "https": [b"HTTP/", b"Server:", b"<html", b"<title"],
    "rdp": [b"\x03\x00\x00", b"RDP"],
    "vnc": [b"RFB ", b"VNC"],
    "telnet": [b"\xff\xfb", b"\xff\xfd", b"login:", b"Password:"],
    "prometheus": [b"prometheus", b"metrics", b"go_build_info"],
    "grafana": [b"grafana", b"Grafana", b"app/dashboards"],
    "elasticsearch": [b"elasticsearch", b"cluster_name", b"lucene_version"],
    "redis": [b"REDIS", b"+PONG", b"ERR unknown command"],
    "mongodb": [b"MongoDB", b"ismaster", b"minWireVersion"],
    "mysql": [b"mysql_native_password", b"MariaDB", b"Protocol::"],
    "postgresql": [b"PostgreSQL", b"FATAL:", b"no pg_hba.conf"],
    "rabbitmq": [b"AMQP", b"RabbitMQ"],
    "kafka": [b"kafka", b"broker"],
    "k8s-api": [b"kubernetes", b"apiservers", b"Kubernetes"],
    "etcd": [b"etcd", b"cluster-id"],
    "docker-registry": [b"registry", b"Docker-Registry", b"docker/registry"],
    "modbus": [b"\x00\x00\x00\x00\x00\x06\x01", b"modbus"],
    "starlink-gateway": [b"starlink", b"gateway", b"spacex"],
    "starlink-telemetry": [b"telemetry", b"starlink", b"satellite"],
    "starlink-config": [b"config", b"dish", b"terminal"],
    "starlink-metrics": [b"metrics", b"starlink", b"spacex"],
    "starlink-health": [b"health", b"status", b"starlink"],
    "starlink-mgmt": [b"management", b"admin", b"starlink"],
}


def is_ip_excluded(ip_str, excluded_networks):
    """Check if IP is in excluded networks."""
    try:
        ip = ipaddress.ip_address(ip_str)
        for net_str in excluded_networks:
            net = ipaddress.ip_network(net_str, strict=False)
            if ip in net:
                return True
    except Exception:
        pass
    return False


def get_ips_from_cidr(cidr_str, excluded_networks, max_ips=50):
    """Get list of IPs from CIDR, respecting exclusions."""
    try:
        network = ipaddress.ip_network(cidr_str, strict=False)
        ips = []
        for ip in network.hosts():
            ip_str = str(ip)
            if not is_ip_excluded(ip_str, excluded_networks):
                ips.append(ip_str)
            if len(ips) >= max_ips:
                break
        return ips
    except Exception as e:
        print(f"[-scan] Error parsing {cidr_str}: {e}", flush=True)
        return []


def scan_port(ip, port, timeout=2):
    """Scan a single port on an IP using netcat."""
    try:
        # Use netcat for TCP connect scan with banner grab
        cmd = ["nc", "-z", "-w", str(timeout), ip, str(port)]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout+1)
        open_port = result.returncode == 0
        
        # Try banner grab if open
        banner = ""
        if open_port:
            try:
                # Send a generic request and read response
                if port in [80, 8080, 8000, 3000, 9000, 9090, 9200]:
                    # HTTP request
                    http_cmd = ["bash", "-c", f"echo -e 'GET / HTTP/1.1\\r\\nHost: {ip}\\r\\n\\r\\n' | nc -w {timeout} {ip} {port}"]
                    http_result = subprocess.run(http_cmd, capture_output=True, text=True, timeout=timeout+1)
                    banner = http_result.stdout[:500]
                elif port in [443, 8443, 9443]:
                    # HTTPS - use openssl
                    ssl_cmd = ["bash", "-c", f"echo -e 'GET / HTTP/1.1\\r\\nHost: {ip}\\r\\n\\r\\n' | openssl s_client -connect {ip}:{port} -quiet 2>/dev/null"]
                    ssl_result = subprocess.run(ssl_cmd, capture_output=True, text=True, timeout=timeout+2)
                    banner = ssl_result.stdout[:500]
                elif port == 22:
                    # SSH banner
                    ssh_cmd = ["bash", "-c", f"nc -w {timeout} {ip} {port} < /dev/null"]
                    ssh_result = subprocess.run(ssh_cmd, capture_output=True, text=True, timeout=timeout+1)
                    banner = ssh_result.stdout[:200] + ssh_result.stderr[:200]
                else:
                    # Generic banner grab
                    gen_cmd = ["bash", "-c", f"nc -w {timeout} {ip} {port} < /dev/null"]
                    gen_result = subprocess.run(gen_cmd, capture_output=True, text=True, timeout=timeout+1)
                    banner = gen_result.stdout[:500] + gen_result.stderr[:500]
            except Exception:
                pass
        
        return {
            "port": port,
            "service": TARGET_PORTS.get(port, "unknown"),
            "open": open_port,
            "banner": banner[:1000] if banner else "",
        }
    except subprocess.TimeoutExpired:
        return {"port": port, "service": TARGET_PORTS.get(port, "unknown"), "open": False, "banner": "", "timeout": True}
    except Exception as e:
        return {"port": port, "service": TARGET_PORTS.get(port, "unknown"), "open": False, "banner": "", "error": str(e)}


def identify_service(banner, port):
    """Identify service from banner."""
    banner_lower = banner.lower().encode() if isinstance(banner, str) else banner.lower()
    for service, patterns in SERVICE_PATTERNS.items():
        for pattern in patterns:
            if pattern in banner_lower:
                return service
    return TARGET_PORTS.get(port, "unknown")


def scan_ip(ip, ports=None):
    """Scan all target ports on a single IP."""
    if ports is None:
        ports = list(TARGET_PORTS.keys())
    
    print(f"[-scan] Scanning {ip}...", flush=True)
    results = {"ip": ip, "ports": [], "timestamp": time.time()}
    
    for port in ports:
        port_result = scan_port(ip, port)
        if port_result["open"]:
            port_result["identified_service"] = identify_service(port_result["banner"], port)
            results["ports"].append(port_result)
            print(f"  [+] {ip}:{port} ({port_result['service']}) - OPEN - {port_result.get('identified_service', 'unknown')}", flush=True)
    
    return results


def scan_cidr(cidr_str, excluded_networks, max_ips=5):
    """Scan all IPs in a CIDR."""
    ips = get_ips_from_cidr(cidr_str, excluded_networks, max_ips)
    results = {"cidr": cidr_str, "hosts": []}
    
    # Parallel scan IPs within CIDR
    with ThreadPoolExecutor(max_workers=3) as executor:
        future_to_ip = {executor.submit(scan_ip, ip): ip for ip in ips}
        for future in as_completed(future_to_ip):
            host_result = future.result()
            if host_result["ports"]:
                results["hosts"].append(host_result)
            time.sleep(0.1)
    
    return results


def main():
    """Main entry point."""
    all_results = {
        "ipv4": [],
        "ipv6": [],
        "summary": {"total_hosts_scanned": 0, "total_open_ports": 0, "services_found": {}},
        "timestamp": time.time(),
    }
    
    # Scan IPv4 CIDRs
    print("[-scan] Starting IPv4 CIDR scans...", flush=True)
    for cidr in IN_SCOPE_IPV4:
        result = scan_cidr(cidr, EXCLUDED_IPV4, max_ips=10)
        all_results["ipv4"].append(result)
        all_results["summary"]["total_hosts_scanned"] += len(result["hosts"])
        for host in result["hosts"]:
            all_results["summary"]["total_open_ports"] += len(host["ports"])
            for port in host["ports"]:
                svc = port.get("identified_service", port["service"])
                all_results["summary"]["services_found"][svc] = all_results["summary"]["services_found"].get(svc, 0) + 1
        time.sleep(1)
    
    # Scan IPv6 CIDR (limited - just first few IPs)
    print("[-scan] Starting IPv6 CIDR scan...", flush=True)
    for cidr in IN_SCOPE_IPV6:
        # IPv6 /40 is huge, just test a few known patterns
        result = scan_cidr(cidr, EXCLUDED_IPV6, max_ips=5)
        all_results["ipv6"].append(result)
        all_results["summary"]["total_hosts_scanned"] += len(result["hosts"])
        for host in result["hosts"]:
            all_results["summary"]["total_open_ports"] += len(host["ports"])
            for port in host["ports"]:
                svc = port.get("identified_service", port["service"])
                all_results["summary"]["services_found"][svc] = all_results["summary"]["services_found"].get(svc, 0) + 1
    
    # Write JSON report
    report_path = Path("/home/chato/chato-desk/second-brain/task-force-null/missions/spacex-bugbounty-2025-11-29/tools/results/iprange-spacex-report.json")
    with open(report_path, "w") as f:
        json.dump(all_results, f, indent=2)
    
    print(f"\n[-scan] IP Range scan complete. Report written to: {report_path}", flush=True)
    print(f"Summary: {all_results['summary']['total_hosts_scanned']} hosts, {all_results['summary']['total_open_ports']} open ports", flush=True)
    print(f"Services: {all_results['summary']['services_found']}", flush=True)


if __name__ == "__main__":
    main()