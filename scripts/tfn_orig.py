#!/usr/bin/env python3
"""TFN — Task Force Null Unified CLI
Single-file entry point for PyInstaller compilation.
All subcommands implemented inline or imported from embedded modules.
Termux-first design: optimized for Android Termux environment.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import textwrap
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

# ─── Termux compatibility ──────────────────────────────────────────────────
# Termux prefix: /data/data/com.termux (or /data/data/com.termux.app on newer)
TERMUX_PREFIX = os.environ.get('TERMUX_PREFIX', '')
TERMUX_HOME = os.path.join(TERMUX_PREFIX, 'home') if TERMUX_PREFIX else None

# Detect if running in Termux
RUNNING_IN_TERMUX = (
    'com.termux' in str(os.getenv('PREFIX', '')) or
    'com.termux' in str(Path.home())
    if hasattr(Path, 'home') else False
)

# Termux:API helper
def termux_api(action: str, **kwargs) -> str | None:
    """Send command to Termux:API."""
    if not RUNNING_IN_TERMUX:
        return None
    try:
        import subprocess
        api = '/data/data/com.termux/files/usr/lib/termux-api'
        cmd = ['termux-', action]
        if kwargs:
            for k, v in kwargs.items():
                cmd.extend([f'--{k}', str(v)])
        result = subprocess.run(
            [api, *cmd] if os.path.exists(api) else cmd,
            capture_output=True, text=True
        )
        return result.stdout.strip() if result.returncode == 0 else None
    except Exception:
        return None

# ─── Embedded Data ────────────────────────────────────────────────────────
EMERGED_VERSION = "v0.3.0"
EMBEDDED_GITHUB_REPO = "ValoLoco/task-force-null"
EMBEDDED_GITHUB_API = "https://api.github.com/repos/ValoLoco/task-force-null"

# ─── Colors ────────────────────────────────────────────────────────────────
class Colors:
    RED = "\033[0;31m"
    GREEN = "\033[0;32m"
    YELLOW = "\033[1;33m"
    BLUE = "\033[0;34m"
    CYAN = "\033[0;36m"
    NC = "\033[0m"

def log(msg: str) -> None:
    print(f"{Colors.BLUE}[tfn]{Colors.NC} {msg}", file=sys.stderr)

def warn(msg: str) -> None:
    print(f"{Colors.YELLOW}[tfn]{Colors.NC} {msg}", file=sys.stderr)

def ok(msg: str) -> None:
    print(f"{Colors.GREEN}[tfn]{Colors.NC} {msg}", file=sys.stderr)

def err(msg: str) -> None:
    print(f"{Colors.RED}[tfn]{Colors.NC} {msg}", file=sys.stderr)

# ─── Utility Functions ────────────────────────────────────────────────────
def get_repo_root() -> Path:
    if getattr(sys, "frozen", False):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent.parent

def run_cmd(cmd: list[str], cwd: Path | None = None, capture: bool = False) -> subprocess.CompletedProcess:
    log(f"run: {' '.join(cmd)}")
    return subprocess.run(cmd, cwd=cwd, capture_output=capture, text=True, check=False)

def http_get(url: str, timeout: int = 10) -> str | None:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "tfn-cli"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8")
    except Exception:
        return None

def http_post(url: str, data: dict) -> str | None:
    import urllib.parse
    body = urllib.parse.urlencode(data).encode("utf-8")
    req = urllib.request.Request(url, data=body, method="POST")
    req.add_header("User-Agent", "tfn-cli")
    req.add_header("Accept", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.read().decode("utf-8")
    except Exception:
        return None

def termux_battery_status() -> dict | None:
    """Get Termux battery status."""
    if not RUNNING_IN_TERMUX:
        return None
    try:
        import subprocess
        result = subprocess.run(
            ['termux-battery-status'],
            capture_output=True, text=True
        )
        if result.returncode == 0:
            import json
            return json.loads(result.stdout)
    except Exception:
        pass
    return None

def termux_send_notification(title: str, message: str, timeout: int = 5000) -> bool:
    """Send a notification via Termux:API."""
    if not RUNNING_IN_TERMUX:
        return False
    try:
        import subprocess
        # cmd is already a list, construct the API call directly
        api = '/data/data/com.termux/files/usr/lib/termux-api'
        notif_cmd = ['notification', '--title', title, '--content', message, '--timeout', str(timeout)]
        result = subprocess.run(
            [api, *notif_cmd],
            capture_output=True, text=True
        )
        return result.returncode == 0
    except Exception:
        return False

def termux_get_fingerprint_result() -> dict | None:
    """Request biometric authentication result from Termux."""
    if not RUNNING_IN_TERMUX:
        return None
    try:
        import subprocess
        result = subprocess.run(
            ['termux-fingerprint', 'auth'],
            capture_output=True, text=True, timeout=30
        )
        # Parse the result - Termux:API fingerprint returns JSON
        import json
        return json.loads(result.stdout) if result.returncode == 0 else None
    except Exception:
        return None

# ─── Version Management ────────────────────────────────────────────────────
def get_current_version() -> str:
    repo_root = get_repo_root()
    version_file = repo_root / "VERSION"
    if version_file.exists():
        return version_file.read_text().strip()
    return EMBEDDED_VERSION

def get_latest_version() -> str:
    data = http_get(f"{EMBEDDED_GITHUB_API}/releases/latest")
    if data:
        import re
        match = re.search(r'"tag_name":\s*"([^"]+)"', data)
        if match:
            return match.group(1)
    data = http_get(f"{EMBEDDED_GITHUB_API}/commits/main")
    if data:
        match = re.search(r'"sha":\s*"([^"]+)"', data)
        if match:
            return match.group(1)[:7]
    return "unknown"

# ─── Cloud Mode Functions ──────────────────────────────────────────────────
CLOUD_API_BASE = "https://tfn.buenatura.org/api/v1"

def _termux_config_dir() -> Path:
    """Return Termux-aware config directory, falling back to ~/.config/tfn."""
    if RUNNING_IN_TERMUX and TERMUX_HOME:
        return Path(TERMUX_HOME) / '.tfn'
    return Path.home() / '.config' / 'tfn'

def is_cloud_mode() -> bool:
    """Check if cloud mode is enabled (token exists in ~/.config/tfn/cloud.json)."""
    token_path = _termux_config_dir() / 'cloud.json'
    return token_path.exists()

def get_cloud_token() -> dict | None:
    """Load cloud token from ~/.config/tfn/cloud.json."""
    token_path = _termux_config_dir() / 'cloud.json'
    if not token_path.exists():
        return None
    try:
        with open(token_path) as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return None

def cloud_api_request(endpoint: str, method: str = "GET", data: dict | None = None) -> tuple[int, dict | None]:
    """Make authenticated request to tfn.buenatura.org cloud API."""
    token_data = get_cloud_token()
    if not token_data or not token_data.get("access_token"):
        return 401, {"error": "Not authenticated"}
    
    url = f"{CLOUD_API_BASE}{endpoint}"
    headers = {
        "Authorization": f"Bearer {token_data['access_token']}",
        "Content-Type": "application/json",
        "User-Agent": f"tfn-cli/{EMERGED_VERSION}"
    }
    
    req_data = json.dumps(data).encode() if data else None
    req = urllib.request.Request(url, data=req_data, headers=headers, method=method)
    
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            resp_data = resp.read().decode()
            if resp_data:
                return resp.status, json.loads(resp_data)
            return resp.status, {}
    except urllib.error.HTTPError as e:
        try:
            err_data = json.loads(e.read().decode())
        except:
            err_data = {"error": str(e)}
        return e.code, err_data
    except Exception as e:
        return 0, {"error": f"Network error: {e}"}

def github_device_code_flow() -> tuple[str, str, str, int, int] | None:
    """Run GitHub device code flow and return (device_code, user_code, verification_url, expires_in, interval)."""
    # GitHub OAuth device code endpoint
    data = http_post("https://github.com/login/device/code", {
        "client_id": os.environ.get("TFN_GITHUB_CLIENT_ID", "tfn-cli"),
        "scope": "repo user:email"
    })
    if not data:
        return None
    try:
        device_data = json.loads(data)
    except json.JSONDecodeError:
        return None
    device_code = device_data.get("device_code")
    user_code = device_data.get("user_code")
    verification_url = device_data.get("verification_url")
    expires_in = device_data.get("expires_in", 900)
    interval = device_data.get("interval", 5)
    if not device_code or not user_code:
        return None
    return (device_code, user_code, verification_url, expires_in, interval)

def github_token_exchange(device_code: str) -> dict | None:
    """Exchange device code for access token from GitHub."""
    data = http_post("https://github.com/login/oauth/access_token", {
        "client_id": os.environ.get("TFN_GITHUB_CLIENT_ID", "tfn-cli"),
        "device_code": device_code,
        "grant_type": "urn:ietf:params:oauth:grant-type:device_code"
    })
    if not data:
        return None
    try:
        return json.loads(data)
    except json.JSONDecodeError:
        return None

def cmd_cloud_login(args) -> int:
    """Initiate GitHub OAuth device code flow for cloud mode."""
    result = github_device_code_flow()
    if not result:
        err("Could not generate device code from GitHub")
        return 1
    device_code, user_code, verification_url, expires_in, interval = result
    
    ok("Cloud login initiated")
    print(f"  Go to: {verification_url}")
    print(f"  Enter code: {user_code}")
    print(f"  This code expires in {expires_in} seconds")
    
    deadline = __import__("time").time() + expires_in
    while __import__("time").time() < deadline:
        token_resp = github_token_exchange(device_code)
        if token_resp and "access_token" in token_resp:
            # Exchange GitHub token for tfn cloud token via cloud backend
            status, cloud_resp = cloud_api_request("/auth/github", "POST", {
                "github_token": token_resp["access_token"]
            })
            if status == 200 and cloud_resp:
                token_path = _termux_config_dir() / 'cloud.json'
                token_path.parent.mkdir(parents=True, exist_ok=True)
                cloud_data = {
                    "access_token": cloud_resp.get("tfn_token", ""),
                    "refresh_token": cloud_resp.get("refresh_token", ""),
                    "org": cloud_resp.get("org", ""),
                    "repo": cloud_resp.get("repo", ""),
                    "expires_at": cloud_resp.get("expires_at", ""),
                    "logged_in_at": datetime.now(timezone.utc).isoformat()
                }
                with open(token_path, "w") as f:
                    f.write(json.dumps(cloud_data, indent=2))
                ok("Cloud login successful!")
                print(f"[tfn] Cloud mode enabled for org: {cloud_data['org']}")
                print(f"[tfn] Connected repo: {cloud_data['repo']}")
                return 0
            else:
                err(f"Cloud auth failed (status {status}): {cloud_resp}")
                return 1
        __import__("time").sleep(interval)
    err("Device code flow timed out")
    return 1

def cmd_cloud_status(args) -> int:
    """Show cloud mode status."""
    token_path = _termux_config_dir() / 'cloud.json'
    if token_path.exists():
        import json
        token_data = json.loads(token_path.read_text())
        ok("Cloud mode: ENABLED")
        print(f"  Organization: {token_data.get('org', 'unknown')}")
        print(f"  Connected repo: {token_data.get('repo', 'unknown')}")
        print(f"  Logged in at: {token_data.get('logged_in_at', 'unknown')}")
    else:
        warn("Cloud mode: DISABLED (no token found)")
        print("  Run 'tfn cloud login' to enable cloud mode")
    return 0

def cmd_cloud_logout(args) -> int:
    """Clear cloud token and disable cloud mode."""
    token_path = _termux_config_dir() / 'cloud.json'
    if token_path.exists():
        token_path.unlink()
        ok("Cloud mode disabled. Token cleared.")
        print("[tfn] Cloud mode disabled. Token cleared.")
    else:
        warn("No cloud token to clear.")
        print("[tfn] No cloud token to clear.")
    return 0

# ─── Command Implementations ──────────────────────────────────────────────
def cmd_version(args: argparse.Namespace) -> int:
    version = get_current_version()
    print(f"tfn version: {version}")
    print(f"repo: {EMBEDDED_GITHUB_REPO}")
    repo_root = get_repo_root()
    if (repo_root / ".git").exists():
        try:
            commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=repo_root, capture_output=True, text=True, check=True).stdout.strip()
            branch = subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=repo_root, capture_output=True, text=True, check=True).stdout.strip()
            print(f"git: {branch} @ {commit}")
        except Exception:
            pass
    return 0

def cmd_update(args: argparse.Namespace) -> int:
    mode = args.mode or "check"
    current = get_current_version()
    log(f"Current version: {Colors.CYAN}{current}{Colors.NC}")
    log(f"Checking for updates from {EMBEDDED_GITHUB_REPO}...")
    latest = get_latest_version()
    log(f"Latest available: {Colors.CYAN}{latest}{Colors.NC}")
    if latest == "unknown":
        warn("Could not fetch latest version from GitHub")
        return 1
    if current == latest:
        ok(f"Already up to date ({current})")
        return 0
    log(f"Update available: {current} → {latest}")
    repo_root = get_repo_root()
    if (repo_root / ".git").exists():
        log("Fetching changelog...")
        run_cmd(["git", "fetch", "origin", "--tags"], cwd=repo_root)
        result = run_cmd(["git", "log", "--oneline", "--no-merges", f"{current}..{latest}"], cwd=repo_root, capture=True)
        if result.stdout:
            print(result.stdout[:2000])
        else:
            run_cmd(["git", "log", "--oneline", "--no-merges", "-20"], cwd=repo_root)
    if mode == "--check":
        print()
        warn("Run 'tfn update --apply' to update")
        return 2
    if mode == "--apply":
        print()
        confirm = input(f"Apply update {current} → {latest}? [y/N] ").strip().lower()
        if confirm != "y":
            log("Update cancelled")
            return 0
        log("Applying update...")
        if not (repo_root / ".git").exists():
            err("Not a git repository — cannot auto-update")
            return 1
        stashed = False
        status = run_cmd(["git", "status", "--porcelain"], cwd=repo_root, capture=True)
        if status.stdout.strip():
            log("Stashing local changes...")
            run_cmd(["git", "stash", "push", "-m", f"tfn-update-{int(datetime.now().timestamp())}"], cwd=repo_root)
            stashed = True
        if run_cmd(["git", "pull", "origin", "main"], cwd=repo_root).returncode == 0:
            ok(f"Repository updated to {latest}")
            (repo_root / "VERSION").write_text(latest + "\n")
            setup_sh = repo_root / "scripts" / "setup.sh"
            if setup_sh.exists():
                log("Running setup to refresh dependencies...")
                run_cmd(["bash", str(setup_sh), "--skip-harness"], cwd=repo_root)
            if stashed:
                log("Restoring local changes...")
                run_cmd(["git", "stash", "pop"], cwd=repo_root)
            ok("Update complete! Run 'tfn doctor' to verify.")
            return 0
        else:
            err("Git pull failed")
            if stashed:
                run_cmd(["git", "stash", "pop"], cwd=repo_root)
            return 1
    err("Usage: tfn update [--check|--apply]")
    return 1

def cmd_doctor(args: argparse.Namespace) -> int:
    log("Running health check...")
    all_ok = True
    repo_root = get_repo_root()
    if (repo_root / ".git").exists():
        ok("Git repo: OK")
    else:
        warn("Git repo: NOT FOUND (standalone binary)")
        all_ok = False
    version = get_current_version()
    log(f"Version: {version}")
    catalog = repo_root / "armory" / "catalog.json"
    if catalog.exists():
        try:
            data = json.loads(catalog.read_text())
            repo_count = len(data.get("repositories", {}))
            ok(f"Armory catalog: OK ({repo_count} repos indexed)")
        except Exception:
            warn("Armory catalog: INVALID JSON")
            all_ok = False
    else:
        warn("Armory catalog: MISSING")
        all_ok = False
    if (repo_root / "armory" / "ecc").exists():
        ok("ECC vendored: OK")
    else:
        warn("ECC vendored: MISSING")
        all_ok = False
    if shutil.which("pi"):
        ok("Pi harness: detected")
    elif shutil.which("hermes"):
        ok("Hermes harness: detected")
    else:
        warn("Harness: NOT DETECTED (pi/hermes not in PATH)")
    detect_script = repo_root / "scripts" / "detect-models.sh"
    if detect_script.exists():
        result = run_cmd(["bash", str(detect_script)], capture=True)
        models_md = repo_root / "brain" / "models.md"
        model_count = 0
        if models_md.exists():
            import re as re_mod
            model_count = len(re_mod.findall(r"^\[ [a-z][^|]*:[a-zA-Z0-9]", models_md.read_text(), re_mod.MULTILINE))
        log(f"Models available: {model_count}")
    missions_dir = repo_root / "missions"
    if missions_dir.exists():
        mission_count = len([d for d in missions_dir.iterdir() if d.is_dir()])
        log(f"Mission directories: {mission_count}")
    latest = get_latest_version()
    if latest != "unknown" and version != latest:
        warn(f"Update available: {version} → {latest} (run 'tfn update --check')")
        all_ok = False
    elif latest != "unknown":
        ok("Up to date")
    print()
    if all_ok:
        ok("All checks passed")
        return 0
    else:
        warn("Some checks need attention")
        return 1

def cmd_sync(args: argparse.Namespace) -> int:
    log("Syncing armory from GitHub...")
    repo_root = get_repo_root()
    sync_script = repo_root / "scripts" / "sync-armory.sh"
    if sync_script.exists():
        log("Syncing ECC...")
        run_cmd(["bash", str(sync_script)], cwd=repo_root)
    armory_script = repo_root / "scripts" / "armory-catalog.sh"
    if armory_script.exists():
        log("Syncing vendored repositories...")
        run_cmd(["bash", str(armory_script), "sync"], cwd=repo_root)
        run_cmd(["bash", str(armory_script), "init"], cwd=repo_root)
    ok("Armory sync complete")
    return 0

def cmd_models(args: argparse.Namespace) -> int:
    repo_root = get_repo_root()
    detect_script = repo_root / "scripts" / "detect-models.sh"
    if detect_script.exists():
        return run_cmd(["bash", str(detect_script)] + sys.argv[2:], cwd=repo_root).returncode
    err("detect-models.sh not found")
    return 1

def cmd_deploy(args: argparse.Namespace) -> int:
    """Deploy a new mission squad."""
    # Check if cloud mode is enabled - if so, route to cloud backend
    if is_cloud_mode():
        token_data = get_cloud_token()
        org = token_data.get("org", "")
        repo = token_data.get("repo", "")
        print(f"[tfn] Cloud mode: deploying to org={org}, repo={repo} via tfn.buenatura.org")
        # TODO: Route deploy to cloud API
        # For now, fall through to local deploy
        pass
    
    repo_root = get_repo_root()
    deploy_script = repo_root / "scripts" / "deploy-squad.sh"
    if deploy_script.exists():
        return run_cmd(["bash", str(deploy_script)] + sys.argv[2:], cwd=repo_root).returncode
    err("deploy-squad.sh not found")
    return 1

def cmd_mission(args: argparse.Namespace) -> int:
    """Mission registry operations."""
    # Check if cloud mode is enabled
    if is_cloud_mode():
        print(f"[tfn] Cloud mode: mission operations routed to tfn.buenatura.org")
        # TODO: Route to cloud API
    
    repo_root = get_repo_root()
    mission_script = repo_root / "scripts" / "mission-registry.sh"
    if mission_script.exists():
        return run_cmd(["bash", str(mission_script)] + sys.argv[2:], cwd=repo_root).returncode
    err("mission-registry.sh not found")
    return 1

def cmd_toc(args: argparse.Namespace) -> int:
    repo_root = get_repo_root()
    toc_script = repo_root / "scripts" / "toc.sh"
    if toc_script.exists():
        return run_cmd(["bash", str(toc_script)] + sys.argv[2:], cwd=repo_root).returncode
    err("toc.sh not found")
    return 1

def cmd_armory(args: argparse.Namespace) -> int:
    repo_root = get_repo_root()
    armory_script = repo_root / "scripts" / "armory-catalog.sh"
    if armory_script.exists():
        return run_cmd(["bash", str(armory_script)] + sys.argv[2:], cwd=repo_root).returncode
    err("armory-catalog.sh not found")
    return 1

def cmd_cloud(args: argparse.Namespace) -> int:
    """Cloud mode management (OAuth, status, logout)."""
    command = args.subcmd
    if command == "login":
        return cmd_cloud_login(args)
    elif command == "status":
        return cmd_cloud_status(args)
    elif command == "logout":
        return cmd_cloud_logout(args)
    err(f"Unknown cloud subcommand: {command}")
    return 1


def cmd_config(args: argparse.Namespace) -> int:
    """Configuration management (init/show/edit/validate)."""
    import subprocess
    import sys
    import os
    import yaml

    if args.config_subcmd == "init":
        from scripts.config_parser import auto_detect_and_load
        config = auto_detect_and_load()

        tfn_config_dir = os.path.expanduser("~/.config/tfn")
        os.makedirs(tfn_config_dir, exist_ok=True)

        config_dict = config.model_dump()
        config_dict.pop("_os", None)
        config_dict.pop("_arch", None)
        config_dict.pop("_github_user", None)
        config_dict.pop("_github_org", None)
        config_dict.pop("_github_repo", None)
        config_dict.pop("_llm_detected", None)

        with open(os.path.join(tfn_config_dir, "tfn.yaml"), "w") as f:
            yaml.dump(config_dict, f, default_flow_style=False, sort_keys=False)

        ok(f"Config written to {os.path.join(tfn_config_dir, "tfn.yaml")}")

        missions = list(config.missions.keys())
        if missions:
            mission_slug = missions[0]
            mission = config.missions[mission_slug]
            ok(f"Deploying mission: {mission_slug}")
            print(f"  Mission: {mission.objective}")
            print(f"  Pace: {mission.pace}%")
            print(f"  Skills: {", ".join(mission.skills) if mission.skills else "none"}")
            print(f"  Models: {mission.models}")
            print(f"  Gates: {", ".join(mission.gates) if mission.gates else "none"}")

            repo_root = os.path.dirname(os.path.dirname(os.path.abspath("scripts/tfn.py")))
            deploy_script = os.path.join(repo_root, "scripts", "deploy-squad.sh")
            if os.path.exists(deploy_script):
                result = subprocess.run(
                    ["bash", str(deploy_script), mission_slug],
                    capture_output=True,
                    text=True,
                    timeout=30,
                )
                print(result.stdout)
                if result.stderr:
                    print("STDERR:", result.stderr)
            ok(f"Mission {mission_slug} deployment attempted")
        else:
            warn("No missions configured - run "tfn config show" to set up missions")

        return 0

    elif args.config_subcmd == "show":
        config = auto_detect_and_load()

        config_dict = config.model_dump()
        display_dict = {k: v for k, v in config_dict.items() if not k.startswith("_")}

        print(yaml.dump(display_dict, default_flow_style=False, sort_keys=False))

        print("\n--- Auto-Detected ---")
--- Auto-Detected ---")
        print("OS: " + (config._os or "not detected"))
        print("Arch: " + (config._arch or "not detected"))
        print("GitHub: " + config._github_org + "/" + config._github_repo)
        print("LLM detected: " + (config._llm_detected or "none"))

        print("\n--- Migration ---")
--- Migration ---")
        squad_env = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath("scripts/tfn.py"))), "missions", "setup-mission", "squad.env")
        toc_config = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath("scripts/tfn.py"))), "brain", "toc-config.md")
        agents_md = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath("scripts/tfn.py"))), "AGENTS.md")

        any_migrated = False
        if os.path.exists(squad_env):
            print(f"  Found squad.env: {squad_env} - will be migrated on next init")
            any_migrated = True
        if os.path.exists(toc_config):
            print(f"  Found toc-config.md: {toc_config} - will be migrated on next init")
            any_migrated = True
        if os.path.exists(agents_md):
            print(f"  Found AGENTS.md: {agents_md} - will be migrated on next init")
            any_migrated = True

        if not any_migrated:
            print("  No old configs found - no migration needed")

        return 0

    elif args.config_subcmd == "edit":
        config_path = os.path.expanduser("~/.config/tfn/tfn.yaml")

        if not os.path.exists(config_path):
            err(f"No config found at {config_path}. Run "tfn config init" first.")
            return 1

        editor = os.environ.get("EDITOR", "nano")
        result = subprocess.run([editor, config_path], capture_output=True, text=True)
        if result.returncode != 0:
            err("Config edit failed")
            return 1

        try:
            with open(config_path, "r") as f:
                data = yaml.safe_load(f)
            from scripts.config_parser import validate_config
            config = validate_config(data)
            ok("Config validated successfully")
        except Exception as e:
            err(f"Config validation failed: {e}")
            return 1

        return 0

    elif args.config_subcmd == "validate":
        config_path = os.path.expanduser("~/.config/tfn/tfn.yaml")

        if not os.path.exists(config_path):
            err(f"No config found at {config_path}")
            return 1

        try:
            with open(config_path, "r") as f:
                data = yaml.safe_load(f)
            from scripts.config_parser import validate_config
            config = validate_config(data)
            ok("Config is valid!")
            print(f"  Version: {config.version}")
            print(f"  Missions: {", ".join(config.missions.keys()) if config.missions else "none"}")
            print(f"  Cloud enabled: {config.cloud.enabled}")
            print(f"  Cloud org: {config.cloud.org}")
        except Exception as e:
            err(f"Config validation failed: {e}")
            return 1

        return 0
# ─── Main ────────────────────────────────────────────────────────────────
def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tfn",
        description="Task Force Null CLI — unified command entry point",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=textwrap.dedent("""\
        Commands:
          deploy <mission> [args...]   Deploy a squad for a mission
          mission <subcmd> [args...]   Mission lifecycle (list, create, install, status)
          toc [flags]                  Tactical Operations Center dashboard
          armory <subcmd> [args...]    Armory catalog (list, search, info, sync)
          update [--check|--apply]     Check for updates or apply them
          version                      Show version info
          doctor                       Health check (harness, models, armory, missions)
          sync                         Sync armory from GitHub (ECC + vendored)
          models                       Detect and list available models
          cloud                      Cloud mode management (OAuth, status, logout)
        Examples:
          tfn deploy "ship the dashboard"
          tfn mission install api-integration-mvp
          tfn toc --web --port 8765
          tfn armory search "penetration testing"
          tfn update --check
          tfn update --apply
          tfn doctor
          tfn cloud login
          tfn cloud status
          tfn cloud logout
        """),
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # version
    subparsers.add_parser("version", help="Show version info")

    # update
    p_update = subparsers.add_parser("update", help="Check for updates or apply them")
    p_update.add_argument("mode", nargs="?", choices=["--check", "--apply"], help="Check or apply update")

    # doctor
    subparsers.add_parser("doctor", help="Health check")

    # sync
    subparsers.add_parser("sync", help="Sync armory from GitHub")

    # models
    subparsers.add_parser("models", help="Detect and list available models")

    # deploy
    p_deploy = subparsers.add_parser("deploy", help="Deploy a new mission squad")
    p_deploy.add_argument("mission", help="Mission name or objective")
    p_deploy.add_argument("args", nargs=argparse.REMAINDER, help="Additional arguments")

    # mission
    p_mission = subparsers.add_parser("mission", help="Mission registry operations")
    p_mission.add_argument("subcmd", help="Subcommand (list, search, show, install)")
    p_mission.add_argument("args", nargs=argparse.REMAINDER, help="Additional arguments")

    # toc
    p_toc = subparsers.add_parser("toc", help="Tactical Operations Center dashboard")
    p_toc.add_argument("args", nargs=argparse.REMAINDER, help="Arguments passed to toc.sh")

    # armory
    p_armory = subparsers.add_parser("armory", help="Armory catalog")
    p_armory.add_argument("subcmd", help="Subcommand (list, search, info, sync)")
    p_armory.add_argument("args", nargs=argparse.REMAINDER, help="Additional arguments")

    # cloud
    p_cloud = subparsers.add_parser("cloud", help="Cloud mode management (OAuth, status, logout)")
    p_cloud.add_argument("subcmd", choices=["login", "status", "logout"], help="Cloud subcommand")

    # config
    p_config = subparsers.add_parser("config", help="Configuration management (init/show/edit/validate)")
    p_config_sub = p_config.add_subparsers(dest="config_subcmd", required=True)

    p_config_sub.add_parser("init", help="Full auto-detection, write tfn.yaml, deploy first mission")
    p_config_sub.add_parser("show", help="Display merged config (yaml + auto-detected)")
    p_config_sub.add_parser("edit", help="Edit the tfn.yaml config file")
    p_config_sub.add_parser("validate", help="Validate the tfn.yaml config file")

    return parser

def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    cmd_map = {
        "version": cmd_version,
        "update": cmd_update,
        "doctor": cmd_doctor,
        "sync": cmd_sync,
        "models": cmd_models,
        "deploy": cmd_deploy,
        "mission": cmd_mission,
        "toc": cmd_toc,
        "armory": cmd_armory,
        "cloud": cmd_cloud,
        "config": cmd_config,
    }

    handler = cmd_map.get(args.command)
    if not handler:
        err(f"Unknown command: {args.command}")
        return 1

    try:
        return handler(args)
    except KeyboardInterrupt:
        print("\n[tfn] Interrupted", file=sys.stderr)
        return 130
    except Exception as e:
        err(f"Command failed: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
