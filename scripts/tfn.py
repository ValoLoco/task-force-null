#!/usr/bin/env python3
"""TFN — Task Force Null Unified CLI
Single-file entry point for PyInstaller compilation.
All subcommands implemented inline or imported from embedded modules.
Termux-first design: optimized for Android Termux environment.
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess  # nosec
import sys
import tempfile
import textwrap
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

# Encryption for cloud token storage
try:
    from cryptography.fernet import Fernet
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    CRYPTO_AVAILABLE = True
except ImportError:
    CRYPTO_AVAILABLE = False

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
        import subprocess  # nosec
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

def info(msg: str) -> None:
    print(f"{Colors.CYAN}[tfn]{Colors.NC} {msg}", file=sys.stderr)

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
        import subprocess  # nosec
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
        import subprocess  # nosec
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
        import subprocess  # nosec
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
    return EMERGED_VERSION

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

def _get_fernet() -> Fernet:
    """Get or create a Fernet cipher for cloud token encryption."""
    from cryptography.fernet import Fernet as _Fernet
    config_dir = _termux_config_dir()
    config_dir.mkdir(parents=True, exist_ok=True)
    key_path = config_dir / '.cloud_key'
    env_key = os.environ.get('TFN_CLOUD_FERNET_KEY')
    if env_key:
        return _Fernet(env_key.encode())
    if key_path.exists():
        key = key_path.read_text().encode()
        return _Fernet(key)
    # Generate and store new key
    key = Fernet.generate_key()
    key_path.write_text(key.decode())
    chmod(key_path, 0o600)
    return _Fernet(key)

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
                # Encrypt the token data before writing
                fernet = _get_fernet()
                encrypted_data = fernet.encrypt(json.dumps(cloud_data).encode())
                with open(token_path, "wb") as f:
                    f.write(encrypted_data)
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
        from cryptography.fernet import Fernet as _Fernet
        fernet = _get_fernet()
        try:
            encrypted = token_path.read_bytes()
            cloud_data = json.loads(fernet.decrypt(encrypted))
            ok("Cloud mode: ENABLED")
            print(f"  Organization: {cloud_data.get('org', 'unknown')}")
            print(f"  Connected repo: {cloud_data.get('repo', 'unknown')}")
            print(f"  Logged in at: {cloud_data.get('logged_in_at', 'unknown')}")
        except Exception as e:
            warn("Cloud mode: ENABLED (token found but unreadable)")
            print(f"  Token found but could not decrypt: {e}")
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


def cmd_cloud_notify(args: argparse.Namespace) -> int:
    """Test notification channels (Slack, Discord, email) via cloud API."""
    subcmd = args.subcmd
    if subcmd != "test":
        err(f"Unknown notify subcommand: {subcmd}")
        return 1

# ─── Autonomous logging ─────────────────────────────────────────────────
def autonomous_log(repo_root: Path, mission: str, task: str, outcome: str) -> None:
    """Append an entry to brain/autonomous-log.jsonl with mission, task, outcome, timestamp."""
    from datetime import datetime, timezone
    log_path = repo_root / "brain" / "autonomous-log.jsonl"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "mission": mission,
        "task": task,
        "outcome": outcome,
    }
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")

# ─── Cron job management ────────────────────────────────────────────────
def cron_status(repo_root: Path) -> int:
    """Show cron job status for autonomous missions."""
    import subprocess
    crontab_path = repo_root / "brain" / "crontab.txt"
    if crontab_path.is_file():
        print("[tfn] Autonomous cron jobs:")
        lines = crontab_path.read_text(encoding="utf-8").splitlines()
        active = [l for l in lines if l.strip() and not l.strip().startswith("#")]
        if active:
            for line in active:
                print(f"  {line}")
        else:
            print("  (no active cron jobs)")
    else:
        print("[tfn] No crontab.txt found - no autonomous cron jobs configured")
    # Check system crontab
    try:
        result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
        if result.returncode == 0 and result.stdout.strip():
            print("[tfn] System crontab entries:")
            for line in result.stdout.splitlines():
                if "tfn" in line.lower() or "autonomous" in line.lower():
                    print(f"  {line}")
    except Exception:
        pass
    return 0

    # Check cloud mode
    if not is_cloud_mode():
        err("Cloud mode not enabled. Run 'tfn cloud login' first.")
        return 1

    print("[tfn] Testing notification channels via cloud API...")
    status, response = cloud_api_request("/webhooks/gate", "POST", {
        "event": "pending",
        "mission_id": "test-" + str(int(datetime.now().timestamp())),
        "mission_name": "Test Mission",
        "gate": "test-gate",
        "details": {"test": True, "triggered_by": "tfn cloud notify test"},
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "actor": "test-cli",
    })

    if status == 200 and response:
        ok(f"Notification test sent! Status: {response.get('message', 'OK')}")
        print(f"  Mission ID: {response.get('mission_id', 'N/A')}")
        print(f"  Event: {response.get('event', 'N/A')}")
        print(f"  Squads notified: {response.get('squads_notified', 0)}")
        print(f"  Total delivered: {response.get('total_delivered', 0)}")

        results = response.get('results', [])
        for r in results:
            print(f"  User: {r.get('github_username', 'unknown')}")
            for n in r.get('notifications', []):
                status_icon = "✅" if n.get('status') == 'delivered' else "❌"
                print(f"    {status_icon} {n.get('channel', 'unknown')}: {n.get('status', 'unknown')}")
        return 0
    else:
        err(f"Notification test failed (status {status}): {response}")
        return 1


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


# ─── Brain Sync: fork-based user-owned data sync ──────────────────────────────

# Brain directories that are user-owned and should sync to fork
BRAIN_DIRS = ["brain", "missions"]
BRAIN_FILES = ["squad.env", "tfn.yaml"]

def _run_git(args: list[str], cwd=None) -> tuple[int, str, str]:
    """Run a git command and return exit code, stdout, stderr."""
    import subprocess
    try:
        result = subprocess.run(["git"] + args, capture_output=True, text=True, cwd=cwd)
        return result.returncode, result.stdout.strip(), result.stderr.strip()
    except FileNotFoundError:
        return 1, "", "git not found"


def _get_fork_url(repo_root) -> str | None:
    """Read the configured fork remote URL from tfn config or git."""
    config_file = repo_root / "brain" / "fork-config.json"
    if config_file.exists():
        import json
        try:
            with open(config_file) as f:
                data = json.load(f)
                return data.get("fork_url")
        except Exception:
            pass
    # Fallback: check git remote
    rc, out, _ = _run_git(["remote", "get-url", "fork"], cwd=repo_root)
    if rc == 0:
        return out
    return None


def cmd_brain_connect(args: argparse.Namespace) -> int:
    """Connect this repo to the user's GitHub fork."""
    repo_root = get_repo_root()
    fork_url = args.fork_url

    if not fork_url:
        err("Please provide your fork URL: tfn brain connect https://github.com/YOURUSER/task-force-null.git")
        return 1

    config_dir = repo_root / "brain"
    config_dir.mkdir(exist_ok=True)
    config_file = config_dir / "fork-config.json"
    import json
    with open(config_file, "w") as f:
        json.dump({"fork_url": fork_url}, f, indent=2)

    # Add fork as a git remote
    rc, out, err_msg = _run_git(["remote", "add", "fork", fork_url], cwd=repo_root)
    if rc != 0 and "already exists" in err_msg:
        rc, out, err_msg = _run_git(["remote", "set-url", "fork", fork_url], cwd=repo_root)

    if rc != 0:
        err(f"Failed to add fork remote: {err_msg}")
        return 1

    ok(f"Fork connected: {fork_url}")
    info("Next: push your local brain to the fork: tfn brain push")
    return 0


def cmd_brain_push(args: argparse.Namespace) -> int:
    """Push local brain (brain/, missions/, etc.) to user's fork."""
    repo_root = get_repo_root()
    fork_url = _get_fork_url(repo_root)
    if not fork_url:
        err("No fork connected. Run: tfn brain connect https://github.com/YOURUSER/task-force-null.git")
        return 1

    # Check git status
    rc, out, _ = _run_git(["status", "--porcelain"], cwd=repo_root)
    if rc != 0:
        err("Not a git repository or git error")
        return 1

    if not out.strip():
        info("Nothing to commit - brain is clean")
        return 0

    # Stage only user-owned directories
    for d in BRAIN_DIRS:
        if (repo_root / d).exists():
            _run_git(["add", d], cwd=repo_root)
    for f in BRAIN_FILES:
        if (repo_root / f).exists():
            _run_git(["add", f], cwd=repo_root)

    # Commit
    commit_msg = f"chore(brain): sync {_get_timestamp()}"
    _run_git(["commit", "-m", commit_msg], cwd=repo_root)

    # Push to fork
    rc, out, err_msg = _run_git(["push", "fork", "HEAD:main"], cwd=repo_root)
    if rc != 0:
        err(f"Failed to push to fork: {err_msg}")
        info("Try: git pull --rebase fork main first to merge remote changes")
        return 1

    ok(f"Brain pushed to fork: {fork_url}")
    return 0


def cmd_brain_pull(args: argparse.Namespace) -> int:
    """Pull latest from user's fork into local brain."""
    repo_root = get_repo_root()
    fork_url = _get_fork_url(repo_root)
    if not fork_url:
        err("No fork connected. Run: tfn brain connect https://github.com/YOURUSER/task-force-null.git")
        return 1

    rc, out, err_msg = _run_git(["pull", "--rebase", "fork", "main"], cwd=repo_root)
    if rc != 0:
        err(f"Failed to pull from fork: {err_msg}")
        return 1

    ok("Brain pulled from fork")
    return 0


def cmd_brain_status(args: argparse.Namespace) -> int:
    """Show sync status between local, fork, and upstream."""
    repo_root = get_repo_root()
    fork_url = _get_fork_url(repo_root)

    print("\n🧠 Brain Sync Status\n")
    print("  Local repo:", repo_root)

    # Check git status
    rc, out, _ = _run_git(["status", "--porcelain"], cwd=repo_root)
    if rc != 0:
        print("  Git: not initialized")
        return 1
    if out.strip():
        changed = len([l for l in out.splitlines() if l.strip()])
        print(f"  Local changes: {changed} uncommitted file(s)")
    else:
        print("  Local changes: none (clean)")

    # Fork status
    if fork_url:
        print(f"  Fork remote: {fork_url}")
        rc, out, err_msg = _run_git(["rev-parse", "--abbrev-ref", "HEAD"], cwd=repo_root)
        branch = out.strip() if rc == 0 else "unknown"
        rc2, ahead_behind, _ = _run_git(["rev-list", "--count", "--left-right", f"{branch}...fork/main"], cwd=repo_root)
        if rc2 == 0:
            left, right = ahead_behind.split("\t")
            print(f"  Ahead of fork: {left} commit(s)")
            print(f"  Behind fork:   {right} commit(s)")
        else:
            print("  Fork status: unable to compare")
    else:
        print("  Fork remote: not connected")
        info("  Run: tfn brain connect https://github.com/YOURUSER/task-force-null.git")

    # Upstream status
    try:
        import subprocess
        result = subprocess.run(["git", "remote", "get-url", "upstream"], capture_output=True, text=True, cwd=repo_root)
        if result.returncode == 0:
            print(f"  Upstream remote: {result.stdout.strip()}")
    except Exception:
        pass

    print()
    return 0


def cmd_index(args) -> int:
    """Handle the brain index command."""
    import subprocess
    import sys

    repo_root = get_repo_root()
    force = getattr(args, "force", False)
    incremental = getattr(args, "incremental", False)

    if incremental:
        print("Running incremental brain indexing...")
        result = subprocess.run(
            [sys.executable, "scripts/brain-index.py", "index", "--incremental"],
            cwd=repo_root,
            capture_output=True,
            text=True,
        )
    elif force:
        print("Running full brain indexing (force re-index)...")
        result = subprocess.run(
            [sys.executable, "scripts/brain-index.py", "index", "--force"],
            cwd=repo_root,
            capture_output=True,
            text=True,
        )
    else:
        print("Running full brain indexing...")
        result = subprocess.run(
            [sys.executable, "scripts/brain-index.py", "index"],
            cwd=repo_root,
            capture_output=True,
            text=True,
        )

    if result.returncode != 0:
        err(f"Indexing failed: {result.stderr}")
        return 1

    print(result.stdout)
    return 0

def cmd_search(args: argparse.Namespace) -> int:
    """Handle brain search command.

    Usage: tfn brain search <query> [--top-k N]
    """
    query = args.query

    if not query:
        err("Error: Query is required.")
        print("Usage: tfn brain search <query> [--top-k N]")
        return 1

    top_k = getattr(args, "top_k", 5)

    print(f"Searching: {query}")

    # Run the brain index search
    search_cmd = [
        sys.executable, "scripts/brain-index.py", "search", query
    ]
    if top_k:
        search_cmd.extend(["--top-k", str(top_k)])

    result = subprocess.run(
        search_cmd,
        cwd=get_repo_root(),
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        err(f"Search failed: {result.stderr}")
        return 1

    # Parse and display results
    try:
        import json
        search_results = json.loads(result.stdout)
    except json.JSONDecodeError:
        print("Search completed but no parseable results returned.")
        print(result.stdout)
        return 0

    if not search_results:
        print("No results found.")
        return 0

    print(f"\nTop {len(search_results)} results:")
    for i, r in enumerate(search_results, 1):
        path = r["rel_path"]
        score = r["score"]
        print(f"  {i}. {path} (score: {score:.4f})")

    return 0


def _get_timestamp() -> str:
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def cmd_brain(args: argparse.Namespace) -> int:
    """Handle brain subcommands."""
    subcmd = args.brain_subcmd
    if subcmd == "connect":
        return cmd_brain_connect(args)
    elif subcmd == "push":
        return cmd_brain_push(args)
    elif subcmd == "pull":
        return cmd_brain_pull(args)
    elif subcmd == "status":
        return cmd_brain_status(args)
    elif subcmd == "index":
        return cmd_index(args)
    elif subcmd == "search":
        return cmd_search(args)
    else:
        err(f"Unknown brain subcommand: {subcmd}")
        return 1


def cmd_models(args: argparse.Namespace) -> int:
    """Model detection + routing management."""
    subcmd = args.model_subcmd
    if subcmd == "list":
        return cmd_models_list(args)
    elif subcmd == "route":
        return cmd_models_route(args)
    elif subcmd == "bind":
        return cmd_models_bind(args)
    else:
        # Default: run detect-models.sh
        repo_root = get_repo_root()
        detect_script = repo_root / "scripts" / "detect-models.sh"
        if detect_script.exists():
            return run_cmd(["bash", str(detect_script)] + sys.argv[2:], cwd=repo_root).returncode
        err("detect-models.sh not found")
        return 1

MODEL_CAPABILITIES = {
    "code": ["builder", "lead", "recon", "command"],
    "fast_qa": ["comms", "recon", "medic-qa"],
    "reasoning": ["command", "lead", "medic-qa"],
    "planning": ["command", "lead"],
    "long_context": ["command", "lead"],
    "tool_use": ["builder", "recon", "command"],
}

OPERATOR_CAPABILITY_MAP = {
    "command": ["reasoning", "long_context", "tool_use", "planning"],
    "lead": ["reasoning", "tool_use", "planning", "long_context"],
    "recon": ["fast_qa", "tool_use"],
    "builder": ["code", "tool_use"],
    "medic-qa": ["fast_qa", "reasoning"],
    "comms": ["fast_qa"],
}

MODEL_BIND_ENV = {
    "command": "MODEL_BIND_COMMAND",
    "lead": "MODEL_BIND_LEAD",
    "recon": "MODEL_BIND_RECON",
    "builder": "MODEL_BIND_BUILDER",
    "medic-qa": "MODEL_BIND_MEDIC_QA",
    "comms": "MODEL_BIND_COMMS",
}

def _load_models_inventory(repo_root: Path) -> list[dict]:
    """Parse models.md inventory table."""
    models_md = repo_root / "brain" / "models.md"
    if not models_md.exists():
        return []
    inventory = []
    content = models_md.read_text()
    # Parse inventory table rows
    for line in content.splitlines():
        line = line.strip()
        if line.startswith("|") and not line.startswith("| model_id"):
            # Skip separator rows (all dashes)
            if set(line.replace("|", "").replace("-", "").replace(" ", "")) == set():
                continue
            parts = [p.strip() for p in line.strip("|").split("|")]
            if len(parts) >= 7:
                inventory.append({
                    "model_id": parts[0],
                    "provider": parts[1],
                    "capabilities": parts[2],
                    "context_tokens": parts[3],
                    "cost_tier": parts[4],
                    "latency_note": parts[5],
                    "reliability_note": parts[6],
                })
    return inventory

def _get_operator_bindings(repo_root: Path) -> dict[str, str]:
    """Read MODEL_BIND_* env vars and model.md profile defaults."""
    bindings = {}
    for operator, env_var in MODEL_BIND_ENV.items():
        val = os.environ.get(env_var)
        if val:
            bindings[operator] = val
    return bindings

def _select_model(operator: str, task_type: str, repo_root: Path, inventory: list[dict] | None = None) -> dict | None:
    """Best-fit-first model selection for an operator + task type."""
    if inventory is None:
        inventory = _load_models_inventory(repo_root)
    if not inventory:
        return None

    # 1. Check explicit operator binding
    bindings = _get_operator_bindings(repo_root)
    if operator in bindings:
        bound_model = bindings[operator]
        for m in inventory:
            if m["model_id"] == bound_model:
                return {**m, "selection_reason": f"operator binding ({MODEL_BIND_ENV[operator]}={bound_model})"}

    # 2. Required capabilities for operator
    required_caps = OPERATOR_CAPABILITY_MAP.get(operator, [])

    # 3. Task type capability filter
    task_caps = MODEL_CAPABILITIES.get(task_type, [])

    # 4. Score each model: count matching capabilities (operator caps + task caps)
    def score(m: dict) -> int:
        caps = m["capabilities"]
        score = 0
        for cap in required_caps:
            if cap in caps:
                score += 2
        for cap in task_caps:
            if cap in caps:
                score += 1
        # Prefer lower cost tier (cheaper = better tiebreaker)
        try:
            score += (5 - int(m["cost_tier"]))
        except Exception:
            pass
        return score

    scored = [(score(m), m) for m in inventory]
    scored.sort(key=lambda x: -x[0])

    if scored and scored[0][0] > 0:
        return {**scored[0][1], "selection_reason": f"best-fit for {operator} ({task_type})"}

    return None

def cmd_models_list(args: argparse.Namespace) -> int:
    """List all available models with capabilities and operator bindings."""
    repo_root = get_repo_root()
    inventory = _load_models_inventory(repo_root)
    if not inventory:
        print("[tfn] No models detected. Run: tfn models")
        return 1

    bindings = _get_operator_bindings(repo_root)
    print("[tfn] Available Models")
    print("=" * 70)
    for m in inventory:
        bound_by = [op for op, mid in bindings.items() if mid == m["model_id"]]
        bound_str = ", ".join(bound_by) if bound_by else "(none)"
        print(f"  {m['model_id']}")
        print(f"    Provider: {m['provider']} | Caps: {m['capabilities']}")
        print(f"    Context: {m['context_tokens']} | Cost Tier: {m['cost_tier']} ({'cheaper' if m['cost_tier'] == '1' else 'standard'})")
        print(f"    Bound to operators: {bound_str}")
        print()
    return 0

def cmd_models_route(args: argparse.Namespace) -> int:
    """Show which model would be selected for an operator + task type."""
    operator = args.operator
    task_type = args.task_type
    repo_root = get_repo_root()
    inventory = _load_models_inventory(repo_root)
    if not inventory:
        print("[tfn] No models detected.")
        return 1

    selection = _select_model(operator, task_type, repo_root, inventory)
    if not selection:
        print(f"[tfn] No suitable model for operator={operator}, task_type={task_type}")
        return 1

    print(f"[tfn] Model Route: {operator} / {task_type}")
    print(f"  Selected: {selection['model_id']}")
    print(f"  Provider: {selection['provider']}")
    print(f"  Capabilities: {selection['capabilities']}")
    print(f"  Context: {selection['context_tokens']}")
    print(f"  Reason: {selection['selection_reason']}")
    return 0

def cmd_models_bind(args: argparse.Namespace) -> int:
    """Bind an operator to a specific model (sets MODEL_BIND_* env var example)."""
    operator = args.operator
    model_id = args.model_id
    repo_root = get_repo_root()
    inventory = _load_models_inventory(repo_root)

    # Validate operator
    if operator not in MODEL_BIND_ENV:
        print(f"[tfn] Unknown operator: {operator}. Valid: {', '.join(MODEL_BIND_ENV.keys())}")
        return 1

    # Validate model exists
    model_exists = any(m["model_id"] == model_id for m in inventory)
    if not model_exists:
        print(f"[tfn] Model not found: {model_id}")
        print("  Run 'tfn model list' to see available models")
        return 1

    env_var = MODEL_BIND_ENV[operator]
    print(f"[tfn] Model Bind: {operator} → {model_id}")
    print(f"  Add to your squad.env or shell env:")
    print(f"    export {env_var}={model_id}")
    print(f"  Or edit missions/<slug>/squad.env and add: {env_var}={model_id}")
    return 0

def cmd_models(args: argparse.Namespace) -> int:
    """Model detection + routing management."""
    subcmd = args.model_subcmd
    if subcmd == "list":
        return cmd_models_list(args)
    elif subcmd == "route":
        return cmd_models_route(args)
    elif subcmd == "bind":
        return cmd_models_bind(args)
    else:
        # Default: run detect-models.sh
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
        ret = run_cmd(["bash", str(deploy_script)] + sys.argv[2:], cwd=repo_root).returncode
        if ret == 0:
            # Auto-commit mission changes to fork after successful deploy
            _brain_auto_commit(repo_root, f"deploy: {args.mission}")
        return ret
    err("deploy-squad.sh not found")
    return 1


def _brain_auto_commit(repo_root, message: str) -> None:
    """Auto-commit mission changes to local repo and push to fork if configured."""
    import subprocess
    
    # Check if there are changes to commit
    result = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True, cwd=repo_root)
    if rc := result.returncode:
        return  # Not a git repo
    
    changed = [l for l in result.stdout.splitlines() if l.strip()]
    if not changed:
        return  # Nothing to commit
    
    # Stage brain/ and missions/ directories
    for d in BRAIN_DIRS:
        if (repo_root / d).exists():
            subprocess.run(["git", "add", d], capture_output=True, cwd=repo_root)
    for f in BRAIN_FILES:
        if (repo_root / f).exists():
            subprocess.run(["git", "add", f], capture_output=True, cwd=repo_root)
    
    # Commit
    subprocess.run(["git", "commit", "-m", message], capture_output=True, cwd=repo_root)
    
    # Push to fork if configured
    fork_url = _get_fork_url(repo_root)
    if fork_url:
        result = subprocess.run(["git", "push", "fork", "HEAD:main"], capture_output=True, text=True, cwd=repo_root)
        if result.returncode == 0:
            ok(f"Mission deployed and pushed to fork")
        else:
            warn(f"Deploy committed locally but push to fork failed: {result.stderr.strip()}")
            info("Run: tfn brain push to sync manually")

# ─── Marketplace Constants ─────────────────────────────────────────────────
MARKETPLACE_API_BASE = "https://tfn.buenatura.org/api/v1/marketplace"
PLATFORM_FEE_PERCENT = 15  # 15% platform fee
STRIPE_FEE_PERCENT = 2.9   # 2.9% Stripe fee
STRIPE_FEE_FIXED = 0.30    # $0.30 Stripe fixed fee

VALID_CATEGORIES = ["security", "api", "data", "research", "prototype", "engineering"]
VALID_LICENSES = ["MIT", "commercial", "custom"]

# ─── GitHub Packages / npm Registry ───────────────────────────────────────
NPM_REGISTRY = "https://npm.pkg.github.com"

def _npm_cmd(cmd_args: list[str], capture: bool = True) -> subprocess.CompletedProcess:
    """Run an npm command with the GitHub Packages registry."""
    full_cmd = ["npm"] + cmd_args + ["--registry", NPM_REGISTRY]
    log(f"run: {' '.join(full_cmd)}")
    return subprocess.run(full_cmd, capture_output=capture, text=True, check=False)

def cmd_mission_search(args) -> int:
    """Search GitHub Packages for @tfn/mission-* packages."""
    query = getattr(args, "query", None) or ""

    log("Searching GitHub Packages for @tfn/mission-* packages...")

    # Try npm search first
    result = _npm_cmd(["search", query, "@tfn/mission-*"], capture=True)

    if result.returncode != 0:
        warn(f"npm search failed: {result.stderr.strip()}")
        return _search_registry_api(query)

    if result.stdout:
        print(result.stdout)
    else:
        print("[tfn] No packages found.")

    return 0

def _search_registry_api(query: str) -> int:
    """Fallback: query npm registry API directly for @tfn scope packages."""
    import urllib.request
    import urllib.parse

    url = "https://api.npmjs.org/search?scope=@tfn"
    if query:
        url += f"&text={urllib.parse.quote(query)}"

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "tfn-cli"})
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode())
    except Exception as e:
        err(f"Registry search failed: {e}")
        return 1

    packages = data.get("objects", [])
    if not packages:
        print("[tfn] No packages found.")
        return 0

    print("[tfn] Available @tfn/mission-* packages:")
    for obj in packages:
        pkg = obj.get("package", {})
        name = pkg.get("name", "unknown")
        version = pkg.get("version", "0.0.0")
        desc = pkg.get("description", "")
        print(f"  {name}@{version} — {desc}")

    return 0

def cmd_mission_install(args) -> int:
    """Install a mission package from GitHub Packages npm registry."""
    package_spec = getattr(args, "package", None)
    if not package_spec:
        print("[tfn] Usage: tfn mission install @tfn/mission-name[@version]")
        return 1

    # Parse package spec: @tfn/mission-api-integration@1.2.0 or @tfn/mission-api-integration
    match = re.match(r'^@tfn/([^/]+)(?:@([\d.]+))?$', package_spec)
    if not match:
        print(f"[tfn] Invalid package spec: {package_spec}")
        print("Usage: tfn mission install @tfn/mission-name[@version]")
        return 1

    pkg_name = "@tfn/" + match.group(1)
    version_spec = match.group(2) or ""
    full_spec = f"{pkg_name}@{version_spec}" if version_spec else pkg_name

    repo_root = get_repo_root()
    installed = get_installed_missions(repo_root)
    mission_slug = match.group(1)

    # Check if already installed
    if mission_slug in installed:
        installed_version = installed[mission_slug]["version"]
        if not version_spec:
            print(f"[tfn] {pkg_name} is already installed at version {installed_version}")
            print(f"  Run 'tfn mission upgrade {pkg_name}' to update")
            return 0

    # Install via npm from GitHub Packages
    log(f"Installing {full_spec} from GitHub Packages...")

    result = _npm_cmd(["install", full_spec], capture=True)

    if result.returncode != 0:
        err(f"npm install failed: {result.stderr.strip()}")
        print("[tfn] Make sure you're authenticated with GitHub Packages:")
        print("  echo '//npm.pkg.github.com/:_authToken=YOUR_TOKEN' > ~/.npmrc")
        print("  npm login --registry=https://npm.pkg.github.com")
        return 1

    ok(f"Installed {full_spec}")

    # Copy mission files from npm package to missions directory
    node_modules = repo_root / "node_modules"
    if node_modules.exists():
        pkg_dir = node_modules / match.group(1)
        if pkg_dir.exists():
            missions_dir = repo_root / "missions"
            missions_dir.mkdir(exist_ok=True)
            mission_dir = missions_dir / mission_slug

            if mission_dir.exists():
                shutil.rmtree(mission_dir)
            mission_dir.mkdir(parents=True)

            for fname in ["mission.yaml", "intel.md", "board.md", "squad.env.tmpl", "package.json"]:
                src = pkg_dir / fname
                if src.exists():
                    shutil.copy2(str(src), str(mission_dir / fname))

            squad_env_tmp = pkg_dir / "squad.env.tmpl"
            if squad_env_tmp.exists():
                content = squad_env_tmp.read_text().replace("@tfn/mission-XXX", pkg_name)
                (mission_dir / "squad.env").write_text(content)

            print(f"[tfn] Mission directory: {mission_dir}")

    return 0

def get_installed_missions(repo_root: Path) -> dict:
    """Get currently installed missions from repo missions directory."""
    missions_dir = repo_root / "missions"
    installed = {}
    if missions_dir.exists():
        for d in missions_dir.iterdir():
            if d.is_dir() and (d / "mission.yaml").exists():
                slug = d.name
                # Try to get version from mission.yaml or use default
                mission_file = d / "mission.yaml"
                if mission_file.exists():
                    import yaml
                    try:
                        with open(mission_file) as f:
                            my = yaml.safe_load(f)
                        version = my.get("version", "1.0.0")
                    except:
                        version = "1.0.0"
                else:
                    version = "1.0.0"
                installed[slug] = {"version": version, "path": d}
    return installed


def get_available_packages(repo_root: Path) -> dict:
    """Get available mission packages from the repo packages directory."""
    packages = {}
    packages_dir = repo_root / "packages"
    if packages_dir.exists():
        for d in packages_dir.iterdir():
            if d.is_dir() and (d / "package.json").exists():
                pkg_file = d / "package.json"
                with open(pkg_file) as f:
                    pkg = json.load(f)
                name = pkg.get("name", d.name)
                version = pkg.get("version", "0.0.0")
                packages[name] = {"version": version, "path": d, "pkg": pkg}
    return packages


def resolve_dependency(package_name: str, installed: dict, available: dict, depth: int = 0, max_depth: int = 5) -> list:
    """Resolve dependencies for a mission package."""
    if depth >= max_depth:
        return []
    
    pkg_info = available.get(package_name, {})
    deps = pkg_info.get("tfn", {}).get("pace_dependencies", [])
    
    resolved = []
    for dep in deps:
        if dep not in installed and dep not in [r for r in resolved]:
            # Try to find the package by name
            pkg_key = dep.replace("@tfn/", "").replace("/", "-")
            if pkg_key in available:
                resolved.append(f"{pkg_key}@{available[pkg_key]['version']}")
                resolved.extend(resolve_dependency(pkg_key, installed, available, depth + 1, max_depth))
        elif dep in installed:
            resolved.append(f"{dep}@{installed[dep]['version']}")
    
    return resolved


def parse_version(v: str) -> tuple:
    """Parse a version string into a comparable tuple of ints."""
    parts = []
    for x in str(v).split("."):
        parts.append(int(x) if x.isdigit() else 0)
    return tuple(parts)


def version_gte(a: str, b: str) -> bool:
    """Return True if version a >= version b (simple SemVer comparison)."""
    return parse_version(a) >= parse_version(b)


def cmd_mission_add(package_spec: str, repo_root: Path) -> int:
    """Install a mission package by npm-style spec.
    
    Usage: tfn mission add @tfn/mission-api-integration
    """
    # Parse package spec: @tfn/mission-api-integration@1.2.0 or @tfn/mission-api-integration
    match = re.match(r'^@tfn/([^/@]+)(?:@([\d.]+))?$', package_spec)
    if not match:
        print(f"[tfn] Invalid package spec: {package_spec}")
        print("Usage: tfn mission add @tfn/mission-name[@version]")
        return 1
    
    pkg_full = "@tfn/" + match.group(1)
    requested_version = match.group(2) or None

    # Mission slug used for on-disk directory (strip @tfn/ prefix)
    mission_slug = match.group(1)  # e.g. "mission-api-integration"

    available = get_available_packages(repo_root)
    installed = get_installed_missions(repo_root)

    if pkg_full not in available:
        print(f"[tfn] Package {pkg_full} not found in available packages")
        print("Available packages:", ", ".join(available.keys()))
        return 1

    pkg_info = available[pkg_full]
    installed_version = installed.get(mission_slug, {}).get("version", "0.0.0")
    available_version = pkg_info["version"]

    # Check if already installed with same or newer version
    if requested_version:
        if installed_version and version_gte(installed_version, requested_version):
            print(f"[tfn] {pkg_full} is already at version {installed_version} (>= {requested_version})")
            return 0
        # fall through: install the requested version
        install_version = requested_version
    elif installed_version and installed_version == available_version:
        print(f"[tfn] {pkg_full} is already installed at version {installed_version}")
        return 0
    else:
        install_version = available_version

    # Create mission directory
    missions_dir = repo_root / "missions"
    missions_dir.mkdir(parents=True, exist_ok=True)

    # Remove existing if present
    if mission_slug in installed:
        shutil.rmtree(installed[mission_slug]["path"])

    # Copy mission files
    mission_dir = missions_dir / mission_slug
    pkg_path = pkg_info["path"]
    mission_dir.mkdir(parents=True, exist_ok=True)

    # Copy mission.yaml, intel.md, board.md, squad.env.tmpl
    shutil.copy2(str(pkg_path / "mission.yaml"), str(mission_dir / "mission.yaml"))
    shutil.copy2(str(pkg_path / "intel.md"), str(mission_dir / "intel.md"))
    shutil.copy2(str(pkg_path / "board.md"), str(mission_dir / "board.md"))
    shutil.copy2(str(pkg_path / "squad.env.tmpl"), str(mission_dir / "squad.env.tmpl"))

    # Also copy package.json for reference
    shutil.copy2(str(pkg_path / "package.json"), str(mission_dir / "package.json"))

    # Write squad.env from template, replacing slug
    squad_env_path = mission_dir / "squad.env"
    squad_env_tmp = pkg_path / "squad.env.tmpl"
    with open(squad_env_tmp) as f:
        content = f.read()
    content = content.replace("@tfn/mission-XXX", pkg_full)
    with open(squad_env_path, 'w') as f:
        f.write(content)

    print(f"[tfn] Installed {pkg_full}@{install_version} mission")
    print(f"[tfn] Mission directory: {mission_dir}")
    print(f"[tfn] Objective: {pkg_info.get('pkg', {}).get('tfn', {}).get('category', 'unknown')}")

    # Resolve and install mission dependencies (pace_dependencies)
    deps = pkg_info.get("pkg", {}).get("tfn", {}).get("pace_dependencies", [])
    if deps:
        print(f"[tfn] Resolving {len(deps)} dependency(ies) for {pkg_full}...")
        for dep in deps:
            dep_spec = dep if dep.startswith("@tfn/") else f"@tfn/{dep}"
            # Avoid reinstalling the package we just added
            if dep_spec == pkg_full:
                continue
            rc = cmd_mission_add(dep_spec, repo_root)
            if rc != 0:
                warn(f"[tfn] Failed to install dependency {dep_spec}")

    return 0


def cmd_mission_upgrade(repo_root: Path) -> int:
    """Check for and install updates for mission packages."""
    installed = get_installed_missions(repo_root)
    available = get_available_packages(repo_root)

    updated = []
    for slug in installed:
        pkg_full = "@tfn/" + slug
        if pkg_full not in available:
            continue
        installed_ver = installed[slug]["version"]
        avail_ver = available[pkg_full]["version"]

        if not version_gte(avail_ver, installed_ver):
            continue
        if avail_ver == installed_ver:
            continue

        # Update the mission files
        pkg_info = available[pkg_full]
        missions_dir = repo_root / "missions"
        pkg_path = pkg_info["path"]
        mission_dir = missions_dir / slug

        # Re-copy mission files
        if mission_dir.exists():
            shutil.rmtree(mission_dir)
        mission_dir.mkdir(parents=True, exist_ok=True)

        shutil.copy2(str(pkg_path / "mission.yaml"), str(mission_dir / "mission.yaml"))
        shutil.copy2(str(pkg_path / "intel.md"), str(mission_dir / "intel.md"))
        shutil.copy2(str(pkg_path / "board.md"), str(mission_dir / "board.md"))
        shutil.copy2(str(pkg_path / "squad.env.tmpl"), str(mission_dir / "squad.env.tmpl"))
        shutil.copy2(str(pkg_path / "package.json"), str(mission_dir / "package.json"))

        # Write squad.env from template
        squad_env_path = mission_dir / "squad.env"
        squad_env_tmp = pkg_path / "squad.env.tmpl"
        with open(squad_env_tmp) as f:
            content = f.read()
        content = content.replace("@tfn/mission-XXX", pkg_full)
        with open(squad_env_path, 'w') as f:
            f.write(content)

        updated.append(f"{pkg_full}@{installed_ver} -> {avail_ver}")
        print(f"[tfn] Updated {pkg_full}@{installed_ver} -> {avail_ver}")

    if not updated:
        print("[tfn] All missions are up to date")

    return 0


def cmd_mission_list_outdated(repo_root: Path) -> int:
    """List outdated mission packages."""
    installed = get_installed_missions(repo_root)
    available = get_available_packages(repo_root)

    outdated = []
    for pkg_full in available:
        slug = pkg_full.replace("@tfn/", "", 1)
        if slug not in installed:
            continue
        installed_ver = installed[slug]["version"]
        avail_ver = available[pkg_full]["version"]

        if version_gte(avail_ver, installed_ver) and avail_ver != installed_ver:
            outdated.append(f"{pkg_full}@{installed_ver} -> {avail_ver}")

    if outdated:
        print("[tfn] Outdated missions:")
        for item in sorted(outdated):
            print(f"  [outdated] {item}")
    else:
        print("[tfn] All missions are up to date")

    # Also list missions not installed yet
    not_installed = [pkg_full for pkg_full in available if pkg_full.replace("@tfn/", "", 1) not in installed]
    if not_installed:
        print("[tfn] Available but not installed:")
        for name in sorted(not_installed):
            print(f"  [available] {name}@{available[name]['version']}")

    return 0


def cmd_mission_list(repo_root: Path, outdated: bool = False) -> int:
    """List mission commands."""
    if outdated:
        return cmd_mission_list_outdated(repo_root)

    installed = get_installed_missions(repo_root)
    available = get_available_packages(repo_root)

    print("[tfn] Installed missions:")
    if installed:
        for name in sorted(installed.keys()):
            print(f"  {name}@{installed[name]['version']}")
    else:
        print("  (none)")

    print()
    print("[tfn] Available packages:")
    if available:
        for name in sorted(available.keys()):
            print(f"  {name}@{available[name]['version']}")
    else:
        print("  (none)")

    return 0


def cmd_mission_publish(slug: str | None, price: str | None, category: str | None, repo_root: Path) -> int:
    """Publish a mission package to GitHub Packages npm registry."""
    if not slug:
        print("[tfn] Usage: tfn mission publish <slug> --price <USD> --category <cat>")
        return 1

    mission_dir = repo_root / "missions" / slug
    if not mission_dir.exists():
        err(f"Mission not found: {slug}")
        print(f"  Available: {', '.join(sorted(d.name for d in (repo_root / 'missions').iterdir() if d.is_dir() and (d / 'package.json').exists()))}")
        return 1

    pkg_file = mission_dir / "package.json"
    if not pkg_file.exists():
        err(f"No package.json in {mission_dir}")
        return 1

    import json
    with open(pkg_file) as f:
        pkg = json.load(f)

    pkg_name = pkg.get("name", f"@tfn/mission-{slug}")
    pkg_version = pkg.get("version", "1.0.0")

    print(f"[tfn] Publishing {pkg_name}@{pkg_version} to GitHub Packages...")
    print(f"  Category: {category or '(none)'}")
    print(f"  Price: ${price or '(free)'}")

    # Check npm auth
    result = _npm_cmd(["whoami"], capture=True)
    if result.returncode != 0:
        err("Not authenticated with GitHub Packages. Run:")
        print("  npm login --registry=https://npm.pkg.github.com")
        print("  # Use your GitHub username and personal access token")
        return 1

    # Publish (run from mission dir so npm finds package.json)
    env = os.environ.copy()
    result = subprocess.run(
        ["npm", "publish", "--access", "public", "--registry", NPM_REGISTRY],
        capture_output=True, text=True, check=False, cwd=str(mission_dir), env=env
    )
    if result.returncode != 0:
        err(f"npm publish failed: {result.stderr.strip()}")
        return 1

    ok(f"Published {pkg_name}@{pkg_version}")
    print(f"  Registry: https://npm.pkg.github.com/{pkg_name}")
    return 0


def cmd_mission_show(slug: str | None, repo_root: Path) -> int:
    """Show mission details from mission.yaml."""
    if not slug:
        print("[tfn] Usage: tfn mission show <slug>")
        return 1

    mission_dir = repo_root / "missions" / slug
    if not mission_dir.exists():
        err(f"Mission not found: {slug}")
        return 1

    mission_file = mission_dir / "mission.yaml"
    pkg_file = mission_dir / "package.json"
    board_file = mission_dir / "board.md"
    intel_file = mission_dir / "intel.md"

    print(f"[tfn] Mission: {slug}")
    print("=" * 50)

    if mission_file.exists():
        import yaml
        with open(mission_file) as f:
            my = yaml.safe_load(f)
        print(f"  Objective: {my.get('objective', '(none)')}")
        skills = my.get("skills", [])
        if skills:
            print(f"  Skills: {', '.join(skills)}")
        models = my.get("models", {})
        if models:
            print(f"  Default model: {models.get('default', '(none)')}")
        gates = my.get("gates", [])
        if gates:
            print(f"  Gates: {', '.join(gates)}")

    if pkg_file.exists():
        import json
        with open(pkg_file) as f:
            pkg = json.load(f)
        print(f"  Package: {pkg.get('name', '(none)')}@{pkg.get('version', '(none)')}")
        tfn_meta = pkg.get("tfn", {})
        if tfn_meta:
            print(f"  Estimated hours: {tfn_meta.get('estimated_hours', '(none)')}")
            tags = tfn_meta.get("tags", [])
            if tags:
                print(f"  Tags: {', '.join(tags)}")

    if board_file.exists():
        print(f"  Board: {board_file}")

    if intel_file.exists():
        print(f"  Intel: {intel_file}")

    print(f"  Install: tfn mission install @tfn/mission-{slug}")
    return 0


def cmd_mission(args: argparse.Namespace) -> int:
    """Mission registry operations - NPM-style mission pack management."""
    # Check if cloud mode is enabled
    if is_cloud_mode():
        print(f"[tfn] Cloud mode: mission operations routed to tfn.buenatura.org")
        # TODO: Route to cloud API
    
    repo_root = get_repo_root()

    subcmd = getattr(args, "mission_subcmd", None)

    if subcmd == "add":
        pkg = getattr(args, "package", None)
        if not pkg:
            print("[tfn] Usage: tfn mission add @tfn/mission-name[@version]")
            return 1
        return cmd_mission_add(pkg, repo_root)
    elif subcmd == "upgrade":
        return cmd_mission_upgrade(repo_root)
    elif subcmd == "list":
        outdated = bool(getattr(args, "outdated", False))
        return cmd_mission_list(repo_root, outdated)
    elif subcmd == "search":
        return cmd_mission_search(args)
    elif subcmd == "install":
        return cmd_mission_install(args)
    elif subcmd == "publish":
        slug = getattr(args, "slug", None)
        price = getattr(args, "price", None)
        category = getattr(args, "category", None)
        return cmd_mission_publish(slug, price, category, repo_root)
    elif subcmd == "show":
        slug = getattr(args, "slug", None)
        return cmd_mission_show(slug, repo_root)
    else:
        print("[tfn] Usage: tfn mission [add|install|upgrade|list|search|show|publish] ...")
        print("  tfn mission install @tfn/mission-api-integration[@1.2.0]")
        print("  tfn mission upgrade")
        print("  tfn mission list [--outdated]")
        print("  tfn mission search <query>")
        print("  tfn mission show <slug>")
        print("  tfn mission publish <slug> --price <USD> --category <cat>")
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

def cmd_watch(args: argparse.Namespace) -> int:
    """Watch live squad status via Supabase Realtime (requires cloud mode)."""
    # Check if cloud mode is enabled
    if not is_cloud_mode():
        print("[tfn] Watch requires cloud mode. Run: tfn cloud login")
        return 1

    # Import and run watch
    import subprocess
    import sys

    repo_root = get_repo_root()
    # Use the Python watch script if available, otherwise fallback
    watch_script = repo_root / "scripts" / "watch.py"
    if watch_script.exists():
        return subprocess.run([sys.executable, str(watch_script)] + sys.argv[2:], cwd=repo_root).returncode
    else:
        # Fallback: try to run via npm if web dashboard is running
        print("[tfn] Watch CLI not yet implemented. Use web dashboard: tfn toc --web")
        print("  Or visit https://task-force-null.buenatura.org/watch after cloud login")
        return 0


def cmd_cloud(args: argparse.Namespace) -> int:
    """Cloud mode management (OAuth, status, logout, notify)."""
    command = args.subcmd
    if command == "login":
        return cmd_cloud_login(args)
    elif command == "status":
        return cmd_cloud_status(args)
    elif command == "logout":
        return cmd_cloud_logout(args)
    elif command == "notify":
        return cmd_cloud_notify(args)
    err(f"Unknown cloud subcommand: {command}")
    return 1
def cmd_autonomous(args: argparse.Namespace) -> int:
    """Autonomous mode management (start/stop/status)."""
    command = args.subcmd
    repo_root = get_repo_root()
    import subprocess  # nosec
    if command == "start":
        # Enable autonomous mode
        toc_config_path = repo_root / "brain" / "toc-config.md"
        if toc_config_path.is_file():
            content = toc_config_path.read_text(encoding="utf-8")
            content = content.replace("AUTONOMOUS_MODE=false", "AUTONOMOUS_MODE=true")
            toc_config_path.write_text(content, encoding="utf-8")
        # Also update squad.env files
        import subprocess
        result = subprocess.run(
            ["bash", str(repo_root / "scripts" / "toc.sh"), "--set-autonomous", "true"],
            cwd=repo_root, capture_output=True, text=True,
        )
        ok("Autonomous mode started")
        autonomous_log(repo_root, "system", "autonomous_start", "autonomous mode enabled")
        print("[tfn] Autonomous mode enabled. Standing cron jobs will run routine missions.")
        return 0
    elif command == "stop":
        # Disable autonomous mode
        toc_config_path = repo_root / "brain" / "toc-config.md"
        if toc_config_path.is_file():
            content = toc_config_path.read_text(encoding="utf-8")
            content = content.replace("AUTONOMOUS_MODE=true", "AUTONOMOUS_MODE=false")
            toc_config_path.write_text(content, encoding="utf-8")
        # Also update squad.env files
        result = subprocess.run(
            ["bash", str(repo_root / "scripts" / "toc.sh"), "--set-autonomous", "false"],
            cwd=repo_root, capture_output=True, text=True,
        )
        ok("Autonomous mode stopped")
        print("[tfn] Autonomous mode disabled. Command will only act on explicit user missions.")
        return 0
    elif command == "status":
        # Check current status
        toc_config_path = repo_root / "brain" / "toc-config.md"
        if toc_config_path.is_file():
            content = toc_config_path.read_text(encoding="utf-8")
            if "AUTONOMOUS_MODE=true" in content:
                ok("Autonomous mode: ENABLED")
                print("[tfn] AUTONOMOUS_MODE=true in toc-config.md")
            else:
                warn("Autonomous mode: DISABLED")
                print("[tfn] AUTONOMOUS_MODE=false in toc-config.md")
        # Check squad.env
        import subprocess
        result = subprocess.run(
            ["bash", str(repo_root / "scripts" / "toc.sh"), "status"],
            cwd=repo_root, capture_output=True, text=True,
        )
        print(result.stdout)
        # Check for running autonomous loop
        pid_file = repo_root / "brain" / "autonomous-loop.pid"
        if pid_file.is_file():
            pid = pid_file.read_text().strip()
            import os
            if os.path.exists(f"/proc/{pid}"):
                ok("Autonomous loop: RUNNING (PID {pid})")
                print(f"[tfn] Autonomous loop running as PID {pid}")
            else:
                warn("Autonomous loop: NOT RUNNING (stale PID)")
                print("[tfn] Stale PID file found, but process not running")
        else:
            ok("Autonomous loop: STOPPED")
            print("[tfn] No autonomous loop process running")
        # Show cron status
        cron_status(repo_root)
        return 0
    elif command == "cron-list":
        cron_status(repo_root)
        return 0
    elif command == "cron-add":
        # Install standing cron jobs for autonomous missions
        crontab_src = repo_root / "brain" / "crontab.txt"
        if not crontab_src.is_file():
            err("brain/crontab.txt not found — cannot install cron jobs")
            return 1
        try:
            result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
            existing = result.stdout if result.returncode == 0 else ""
        except Exception:
            existing = ""
        new_entries = crontab_src.read_text(encoding="utf-8")
        active_new = [l.strip() for l in new_entries.splitlines() if l.strip() and not l.strip().startswith("#")]
        active_existing = [l.strip() for l in existing.splitlines() if l.strip() and not l.strip().startswith("#")]
        to_add = [l for l in active_new if l not in active_existing]
        if to_add:
            combined = existing.rstrip() + "\n" + "\n".join(to_add) + "\n"
            proc = subprocess.run(["crontab", "-"], input=combined, capture_output=True, text=True)
            if proc.returncode == 0:
                ok("Cron jobs installed for autonomous missions")
                autonomous_log(repo_root, "system", "cron_add", "installed standing cron jobs for autonomous missions")
                print("[tfn] Installed standing cron jobs from brain/crontab.txt")
                return 0
            else:
                err(f"Failed to install cron jobs: {proc.stderr.strip()}")
                return 1
        else:
            print("[tfn] Cron jobs already installed")
            return 0
    elif command == "cron-remove":
        # Remove TFN cron jobs from system crontab
        try:
            result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
            if result.returncode != 0:
                warn("No system crontab — nothing to remove")
                return 0
        except Exception:
            warn("crontab not available")
            return 0
        crontab_src = repo_root / "brain" / "crontab.txt"
        if crontab_src.is_file():
            lines_to_remove = [l.strip() for l in crontab_src.read_text(encoding="utf-8").splitlines() if l.strip() and not l.strip().startswith("#")]
        else:
            lines_to_remove = []
        existing_lines = result.stdout.splitlines()
        filtered = [l for l in existing_lines if not any(t and t in l for t in lines_to_remove)]
        if len(filtered) == len(existing_lines):
            print("[tfn] No TFN cron jobs found in system crontab")
            return 0
        if not filtered:
            subprocess.run(["crontab", "-r"], capture_output=True)
            ok("Cron jobs removed (crontab cleared)")
        else:
            combined = "\n".join(filtered) + "\n"
            subprocess.run(["crontab", "-"], input=combined, capture_output=True)
            ok("Cron jobs removed from system crontab")
        autonomous_log(repo_root, "system", "cron_remove", "removed TFN cron jobs")
        print("[tfn] Removed TFN cron jobs")
        return 0
    else:
        err(f"Unknown autonomous subcommand: {command}")
        print("Usage: tfn autonomous start|stop|status|cron-add|cron-remove|cron-list")
        return 1
def cmd_config(args: argparse.Namespace) -> int:
    """Configuration management (init/show/edit/validate)."""
    import subprocess  # nosec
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
            warn("No missions configured - run 'tfn config show' to set up missions")

        return 0

    elif args.config_subcmd == "show":
        config = auto_detect_and_load()

        config_dict = config.model_dump()
        display_dict = {k: v for k, v in config_dict.items() if not k.startswith("_")}

        print(yaml.dump(display_dict, default_flow_style=False, sort_keys=False))

        print("\n--- Auto-Detected ---")
        print("OS: " + (config._os or "not detected"))
        print("Arch: " + (config._arch or "not detected"))
        print("GitHub: " + config._github_org + "/" + config._github_repo)
        print("LLM detected: " + (config._llm_detected or "none"))

        print("\n--- Migration ---")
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
            err(f'No config found at {config_path}. Run "tfn config init" first.')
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
          cloud                        Cloud mode management (OAuth, status, logout)
          memory                       MemPalace memory layer (log, search, status, config)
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
          tfn memory log --task "..." --ran-on "..." --result "..." --path "..."
          tfn memory search "query"
          tfn memory status
          tfn memory config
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
    p_models = subparsers.add_parser("models", help="Detect and list available models")
    p_models_sub = p_models.add_subparsers(dest="model_subcmd")
    p_models_list = p_models_sub.add_parser("list", help="List all models with capabilities and bindings")
    p_models_route = p_models_sub.add_parser("route", help="Route operator+task to best-fit model")
    p_models_route.add_argument("operator", help="Operator role (command, lead, recon, builder, medic-qa, comms)")
    p_models_route.add_argument("task_type", help="Task type (code, fast_qa, reasoning, planning, long_context, tool_use)")
    p_models_bind = p_models_sub.add_parser("bind", help="Bind operator to a model (shows env var to set)")
    p_models_bind.add_argument("operator", help="Operator role")
    p_models_bind.add_argument("model_id", help="Model ID to bind")

    # deploy
    p_deploy = subparsers.add_parser("deploy", help="Deploy a new mission squad")
    p_deploy.add_argument("mission", help="Mission name or objective")
    p_deploy.add_argument("args", nargs=argparse.REMAINDER, help="Additional arguments")

    # mission
    p_mission = subparsers.add_parser("mission", help="Mission registry operations")
    p_mission_sub = p_mission.add_subparsers(dest="mission_subcmd", required=True)

    # list subcommand
    p_mission_list = p_mission_sub.add_parser("list", help="List all missions")
    p_mission_list.add_argument("--outdated", action="store_true", help="Show outdated missions")

    # add subcommand (NPM-style install)
    p_mission_add = p_mission_sub.add_parser("add", help="Add a mission package (NPM-style)")
    p_mission_add.add_argument("package", help="Package spec: @tfn/mission-name[@version]")

    # upgrade subcommand
    p_mission_sub.add_parser("upgrade", help="Upgrade installed missions to latest versions")

    # search subcommand
    p_mission_search = p_mission_sub.add_parser("search", help="Search missions")
    p_mission_search.add_argument("query", nargs="?", help="Search query")

    # show subcommand
    p_mission_show = p_mission_sub.add_parser("show", help="Show mission details")
    p_mission_show.add_argument("slug", help="Mission slug")

    # publish subcommand
    p_mission_publish = p_mission_sub.add_parser("publish", help="Publish mission for sale")
    p_mission_publish.add_argument("slug", help="Mission slug")
    p_mission_publish.add_argument("--price", required=True, help="Price in USD")
    p_mission_publish.add_argument("--category", help="Category (security, api, data, research, prototype)")

    # install subcommand
    p_mission_install = p_mission_sub.add_parser("install", help="Install a mission package")
    p_mission_install.add_argument("package", help="Package spec: @tfn/mission-name[@version]")

    # toc
    p_toc = subparsers.add_parser("toc", help="Tactical Operations Center dashboard")
    p_toc.add_argument("args", nargs=argparse.REMAINDER, help="Arguments passed to toc.sh")

    # watch
    p_watch = subparsers.add_parser("watch", help="Watch live squad status via Supabase Realtime (cloud mode)")

    # armory
    p_armory = subparsers.add_parser("armory", help="Armory catalog")
    p_armory.add_argument("subcmd", help="Subcommand (list, search, info, sync)")
    p_armory.add_argument("args", nargs=argparse.REMAINDER, help="Additional arguments")

    # cloud
    p_cloud = subparsers.add_parser("cloud", help="Cloud mode management (OAuth, status, logout, notify)")
    p_cloud.add_argument("subcmd", choices=["login", "status", "logout", "notify"], help="Cloud subcommand")

    # autonomous
    p_autonomous = subparsers.add_parser("autonomous", help="Autonomous mode management (start/stop/status)")
    p_autonomous.add_argument("subcmd", choices=["start", "stop", "status", "cron-add", "cron-remove", "cron-list"], help="Autonomous subcommand")

    # config
    p_config = subparsers.add_parser("config", help="Configuration management (init/show/edit/validate)")
    p_config_sub = p_config.add_subparsers(dest="config_subcmd", required=True)

    p_config_sub.add_parser("init", help="Full auto-detection, write tfn.yaml, deploy first mission")
    p_config_sub.add_parser("show", help="Display merged config (yaml + auto-detected)")
    p_config_sub.add_parser("edit", help="Edit the tfn.yaml config file")
    p_config_sub.add_parser("validate", help="Validate the tfn.yaml config file")

    # brain
    p_brain = subparsers.add_parser("brain", help="Brain sync to user's GitHub fork (user-owned data)")
    p_brain_sub = p_brain.add_subparsers(dest="brain_subcmd", required=True)
    p_brain_connect = p_brain_sub.add_parser("connect", help="Connect to your GitHub fork")
    p_brain_connect.add_argument("fork_url", help="Your fork URL (e.g. https://github.com/YOURUSER/task-force-null.git)")
    p_brain_index = p_brain_sub.add_parser("index", help="Index brain files for search")
    p_brain_index.add_argument("--force", action="store_true", help="Force re-index all files")
    p_brain_index.add_argument("--incremental", action="store_true", help="Only index changed files")
    p_brain_index.add_argument("--generate-index-md", action="store_true", help="Generate brain/index.generated.md (on demand; not the committed stub)")
    p_brain_search = p_brain_sub.add_parser("search", help="Search indexed brain content")
    p_brain_search.add_argument("query", help="Search query")
    p_brain_search.add_argument("--top-k", type=int, default=5, help="Number of results (default: 5)")

    # skill
    p_skill = subparsers.add_parser("skill", help="Skill plugin management (build, load)")
    p_skill_sub = p_skill.add_subparsers(dest="skill_subcmd", required=True)

    # skill build
    p_skill_build = p_skill_sub.add_parser("build", help="Build a skill to WASM")
    p_skill_build.add_argument("skill_name", help="Name of the skill to build")
    p_skill_build.add_argument("--language", "-l", choices=["rust", "go", "typescript"], default="rust", help="Programming language")

    # skill load
    p_skill_load = p_skill_sub.add_parser("load", help="Load and run a skill in sandbox")
    p_skill_load.add_argument("skill_name", help="Name of the skill to load")
    p_skill_load.add_argument("--wasm", help="Path to WASM file (downloads if not provided)")

    # poll
    p_poll = subparsers.add_parser(
        "poll", help="Compare manifest hash to .tfn-synced-hash"
    )
    p_poll.add_argument(
        "--local",
        help="Local manifest.json path (skip network fetch)",
    )
    p_poll.add_argument(
        "--pull",
        action="store_true",
        help="Fast-forward pull when hash changed",
    )

    # provision
    p_provision = subparsers.add_parser(
        "provision", help="Provision and align a task force checkout"
    )
    p_provision.add_argument("name", help="Task force name")
    p_provision.add_argument("--repo-dir", help="Repository directory")
    p_provision.add_argument(
        "--dry-run",
        action="store_true",
        help="Print actions without executing",
    )

    # memory
    p_memory = subparsers.add_parser("memory", help="MemPalace memory layer (log, search, status, config)")
    p_memory_sub = p_memory.add_subparsers(dest="memory_subcmd", required=True)

    p_memory_log = p_memory_sub.add_parser("log", help="Log task activity to MemPalace")
    p_memory_log.add_argument("--task", required=True, help="Task description")
    p_memory_log.add_argument("--ran-on", required=True, help="Timestamp when task ran")
    p_memory_log.add_argument("--result", required=True, help="Task result/outcome")
    p_memory_log.add_argument("--path", required=True, help="Path to task artifacts")
    p_memory_log.add_argument("--bot", help="Bot slug (default: tfn-cli)")

    p_memory_search = p_memory_sub.add_parser("search", help="Search MemPalace")
    p_memory_search.add_argument("query", help="Search query")
    p_memory_search.add_argument("--top-k", type=int, default=5, help="Number of results (default: 5)")

    p_memory_sub.add_parser("status", help="Show MemPalace connection status")
    p_memory_sub.add_parser("config", help="Show MemPalace configuration")

    # pi-setup
    p_pi_setup = subparsers.add_parser(
        "pi-setup", help="Interactive Raspberry Pi / Termux provisioning wizard"
    )
    p_pi_setup.add_argument(
        "--non-interactive",
        action="store_true",
        help="Run without prompts (use env vars or defaults)",
    )
    p_pi_setup.add_argument(
        "--name",
        help="Task force name (default: pi-taskforce)",
    )
    p_pi_setup.add_argument(
        "--repo-dir",
        help="Repository directory (default: ~/task-force-null)",
    )
    p_pi_setup.add_argument(
        "--mempalace-dsn",
        help="MemPalace PostgreSQL DSN",
    )
    p_pi_setup.add_argument(
        "--mempalace-namespace",
        help="MemPalace namespace (default: <name>-pi)",
    )
    p_pi_setup.add_argument(
        "--link-api",
        help="TFN Link API URL (Mission Control)",
    )
    p_pi_setup.add_argument(
        "--link-ws",
        help="TFN Link WebSocket URL",
    )
    p_pi_setup.add_argument(
        "--cron",
        action="store_true",
        help="Install cron jobs for poll, link status, AAR sync",
    )

    return parser


def cmd_poll(args: argparse.Namespace) -> int:
    repo_root = get_repo_root()
    script = repo_root / "scripts" / "tfn-poll.sh"
    if not script.is_file():
        err("tfn-poll.sh not found")
        return 1
    cmd = [str(script)]
    if args.local:
        cmd.extend(["--local", str(args.local)])
    if args.pull:
        cmd.append("--pull")
    env = os.environ.copy()
    env.setdefault("TFN_REPO_ROOT", str(repo_root))
    env.setdefault("TFN_SYNCED_HASH_FILE", str(repo_root / ".tfn-synced-hash"))
    result = subprocess.run(cmd, env=env, check=False)  # nosec
    return result.returncode


def cmd_provision(args: argparse.Namespace) -> int:
    repo_root = get_repo_root()
    script = repo_root / "scripts" / "provision-taskforce.sh"
    if not script.is_file():
        err("provision-taskforce.sh not found")
        return 1
    cmd = [str(script), args.name]
    if args.repo_dir:
        cmd.extend(["--repo-dir", str(args.repo_dir)])
    if args.dry_run:
        cmd.append("--dry-run")
    result = subprocess.run(cmd, check=False)  # nosec
    return result.returncode


def cmd_skill(args: argparse.Namespace) -> int:
    """Handle skill commands."""
    if args.skill_subcmd == "build":
        return cmd_skill_build(args)
    elif args.skill_subcmd == "load":
        return cmd_skill_load(args)
    else:
        err(f"Unknown skill subcommand: {args.skill_subcmd}")
        return 1


def cmd_skill_build(args: argparse.Namespace) -> int:
    """Build a skill to WASM."""
    from pathlib import Path
    import subprocess  # nosec
    import sys
    
    skill_name = args.skill_name
    skill_dir = Path(".")
    
    # Check if skill directory exists
    if not (skill_dir / skill_name).exists():
        # Try looking in armory
        armory_dir = Path("armory") / "artex" / "skills"
        if armory_dir.exists():
            for skill_dir_existing in armory_dir.iterdir():
                if skill_dir_existing.is_dir() and (skill_dir_existing / "SKILL.md").exists():
                    skill_name = skill_dir_existing.name
                    break
    
    # Build the skill
    ws_script = Path(".") / "compiler" / "build_skill.py"
    if ws_script.exists():
        result = subprocess.run(
            [sys.executable, str(ws_script), "--language", args.language, skill_name],
            cwd=str(skill_dir),
            capture_output=True,
            text=True
        )
        if result.returncode != 0:
            err(f"WASM build failed: {result.stderr}")
            return 1
        ok(f"WASM skill built: {skill_name}.wasm ({len(result.stdout) if result.stdout else 0} bytes)")
    else:
        err("Skill compiler not found")
        return 1
    
    return 0


def cmd_skill_load(args: argparse.Namespace) -> int:
    """Load and run a skill in sandbox."""
    from pathlib import Path
    import subprocess  # nosec
    import json
    import os
    
    skill_name = args.skill_name
    wasm_path = Path(args.wasm) if args.wasm else None
    
    # Look for the WASM file
    skill_dir = Path(".")
    wasm_file = wasm_path or (skill_dir / f"{skill_name}.wasm")
    
    if not wasm_file.exists():
        # Try armory skills
        armory_dir = Path("armory") / "artex" / "skills" / skill_name
        if armory_dir.exists():
            # Check for existing WASM
            wasm_candidates = list(armory_dir.glob("*.wasm")) + list(armory_dir.glob("skill_*.wasm"))
            if wasm_candidates:
                wasm_file = wasm_candidates[0]
            else:
                err(f"No WASM found for skill {skill_name} in armory")
                return 1
        else:
            err(f"Skill {skill_name} not found")
            return 1
    
    # Read the WASM file
    try:
        with open(wasm_file, "rb") as f:
            wasm_bytes = f.read()
    except Exception as e:
        err(f"Failed to read WASM file: {e}")
        return 1
    
    # TODO: Load and execute WASM in sandbox
    # For now, just verify the file and show metadata
    ok(f"Skill {skill_name} loaded: {len(wasm_bytes)} bytes")
    
    # Parse metadata from WASM (simple approach)
    # In production, use wasmtime/wasmer to instantiate and call metadata()
    try:
        # Try to find JSON metadata in the WASM
        content = wasm_bytes.decode("utf-8", errors="replace")
        if '{"' in content and '}' in content:
            # Find JSON object
            start = content.find("{")
            end = content.rfind("}") + 1
            json_str = content[start:end]
            meta = json.loads(json_str)
            ok(f"Skill metadata: {meta.get('name', 'unknown')} v{meta.get('version', 'unknown')}")
    except:
        pass  # Not all skills have embedded JSON metadata
    
    return 0


# ─── MemPalace Memory Layer ──────────────────────────────────────────────
def _load_mempalace_config(repo_root: Path) -> dict:
    """Load MemPalace config from brain/mempalace-config.md."""
    config_file = repo_root / "brain" / "mempalace-config.md"
    if not config_file.exists():
        return {}
    content = config_file.read_text()
    config = {}
    for line in content.splitlines():
        if "|" in line and not line.startswith("| Setting"):
            parts = [p.strip() for p in line.split("|")]
            if len(parts) >= 4:
                key = parts[1].strip("`")
                value = parts[2].strip("`")
                if key and value:
                    config[key] = value
    return config


def cmd_memory(args: argparse.Namespace) -> int:
    """MemPalace memory layer operations (log, search, status, config)."""
    subcmd = args.memory_subcmd
    repo_root = get_repo_root()
    config = _load_mempalace_config(repo_root)

    if subcmd == "log":
        task = args.task
        ran_on = args.ran_on
        result = args.result
        path = args.path
        bot = args.bot or "tfn-cli"

        if not task or not ran_on or not result or not path:
            err("Usage: tfn memory log --task \"...\" --ran-on \"...\" --result \"...\" --path \"...\" [--bot <slug>]")
            return 1

        brain_log = repo_root / "scripts" / "brain-log"
        if brain_log.exists():
            cmd = [str(brain_log), "--bot", bot, "--task", task, "--ran-on", ran_on, "--result", result, "--path", path]
            ret = run_cmd(cmd, cwd=repo_root).returncode
            return ret
        else:
            brain_log = Path("/workspace/second-brain/scripts/brain-log")
            if brain_log.exists():
                cmd = [str(brain_log), "--bot", bot, "--task", task, "--ran-on", ran_on, "--result", result, "--path", path]
                ret = run_cmd(cmd).returncode
                return ret
            err("brain-log script not found")
            return 1

    elif subcmd == "search":
        query = args.query
        if not query:
            err("Usage: tfn memory search <query>")
            return 1

        brain_search = Path.home() / "bin" / "brain-search"
        if brain_search.exists():
            cmd = [str(brain_search), query]
            ret = run_cmd(cmd).returncode
            return ret

        brain_index = repo_root / "scripts" / "brain-index.py"
        if brain_index.exists():
            import sys
            cmd = [sys.executable, str(brain_index), "search", query]
            if args.top_k:
                cmd.extend(["--top-k", str(args.top_k)])
            ret = run_cmd(cmd, cwd=repo_root).returncode
            return ret

        err("brain-search not found. Install MemPalace or run from workspace with brain-search in PATH")
        return 1

    elif subcmd == "status":
        ok("MemPalace Memory Layer Status")
        print(f"  Backend: {config.get('backend', 'pgvector')}")
        print(f"  DSN: {config.get('dsn', 'postgresql://chato@localhost/brain')}")
        print(f"  Namespace: {config.get('namespace', 'chato-brain')}")
        print(f"  Embedding Model: {config.get('embedding_model', 'embeddinggemma')}")
        print(f"  MCP Server: {config.get('mcp_server', 'http://127.0.0.1:2021/mcp')}")
        print(f"  Task Log Script: {config.get('task_log_script', '/workspace/second-brain/scripts/brain-log')}")

        brain_log = repo_root / "scripts" / "brain-log"
        if brain_log.exists():
            ok("  brain-log script: FOUND (local)")
        else:
            brain_log = Path("/workspace/second-brain/scripts/brain-log")
            if brain_log.exists():
                ok("  brain-log script: FOUND (workspace)")
            else:
                warn("  brain-log script: NOT FOUND")

        brain_search = Path.home() / "bin" / "brain-search"
        if brain_search.exists():
            ok("  brain-search: FOUND")
        else:
            warn("  brain-search: NOT FOUND (install MemPalace or add to PATH)")

        return 0

    elif subcmd == "config":
        ok("MemPalace Configuration (brain/mempalace-config.md)")
        for key, value in config.items():
            print(f"  {key}: {value}")
        return 0

        return 1


# ─── Pi Setup Wizard ──────────────────────────────────────────────────────
def cmd_pi_setup(args: argparse.Namespace) -> int:
    """Interactive Raspberry Pi / Termux provisioning wizard."""
    import os
    import sys
    import subprocess
    from pathlib import Path

    repo_root = get_repo_root()

    # Default values
    defaults = {
        "name": "pi-taskforce",
        "repo_dir": str(Path.home() / "task-force-null"),
        "mempalace_dsn": "postgresql://chato@192.168.1.50/brain",
        "mempalace_namespace": "",
        "link_api": "https://task-force-null.buenatura.org",
        "link_ws": "wss://task-force-null.buenatura.org/ws/tfn",
        "cron": True,
    }

    # Override with CLI args
    config = defaults.copy()
    if args.name:
        config["name"] = args.name
    if args.repo_dir:
        config["repo_dir"] = args.repo_dir
    if args.mempalace_dsn:
        config["mempalace_dsn"] = args.mempalace_dsn
    if args.mempalace_namespace:
        config["mempalace_namespace"] = args.mempalace_namespace
    elif not args.non_interactive:
        config["mempalace_namespace"] = f"{config['name']}-pi"
    if args.link_api:
        config["link_api"] = args.link_api
    if args.link_ws:
        config["link_ws"] = args.link_ws
    if args.cron:
        config["cron"] = args.cron

    # Interactive prompts
    if not args.non_interactive:
        ok("TFN Pi Setup Wizard")
        print("━" * 50)
        print("This wizard will provision a Task Force Null deployment")
        print("on this Raspberry Pi / Termux device.")
        print("")

        # Name
        name = input(f"Task force name [{config['name']}]: ").strip()
        if name:
            config["name"] = name

        # Repo dir
        repo_dir = input(f"Repository directory [{config['repo_dir']}]: ").strip()
        if repo_dir:
            config["repo_dir"] = repo_dir

        # MemPalace DSN
        dsn = input(f"MemPalace DSN [{config['mempalace_dsn']}]: ").strip()
        if dsn:
            config["mempalace_dsn"] = dsn

        # MemPalace namespace
        ns = input(f"MemPalace namespace [{config['mempalace_namespace']}]: ").strip()
        if ns:
            config["mempalace_namespace"] = ns
        elif not config["mempalace_namespace"]:
            config["mempalace_namespace"] = f"{config['name']}-pi"

        # Link API
        api = input(f"Mission Control API URL [{config['link_api']}]: ").strip()
        if api:
            config["link_api"] = api

        # Link WS
        ws = input(f"Mission Control WS URL [{config['link_ws']}]: ").strip()
        if ws:
            config["link_ws"] = ws

        # Cron
        cron_ans = input(f"Install cron jobs? (poll, link status, AAR sync) [Y/n]: ").strip().lower()
        if cron_ans in ("n", "no"):
            config["cron"] = False

        print("")
        ok("Configuration:")
        for k, v in config.items():
            print(f"  {k}: {v}")
        print("")

        confirm = input("Proceed with setup? [Y/n]: ").strip().lower()
        if confirm in ("n", "no"):
            warn("Setup cancelled")
            return 0

    # Execute setup steps
    steps = [
        ("Clone / fast-forward repo", lambda: _pi_setup_repo(config, repo_root)),
        ("Write squad.env", lambda: _pi_setup_squad_env(config, repo_root)),
        ("Copy brain-log script", lambda: _pi_setup_brain_log(config, repo_root)),
        ("Test MemPalace connection", lambda: _pi_setup_test_mempalace(config)),
        ("TFN Link handshake", lambda: _pi_setup_link_handshake(config)),
        ("Install cron jobs", lambda: _pi_setup_cron(config) if config["cron"] else (True, "Skipped")),
    ]

    for step_name, step_fn in steps:
        print(f"[tfn] {step_name}...", end=" ", flush=True)
        try:
            result = step_fn()
            if isinstance(result, tuple):
                success, msg = result
                if success:
                    print("OK")
                    if msg:
                        print(f"       {msg}")
                else:
                    print("FAILED")
                    print(f"       {msg}")
                    return 1
            else:
                if result:
                    print("OK")
                else:
                    print("FAILED")
                    return 1
        except Exception as e:
            print("ERROR")
            print(f"       {e}")
            return 1

    ok("✅ Pi setup complete!")
    print(f"  Task force: {config['name']}")
    print(f"  Repo: {config['repo_dir']}")
    print(f"  MemPalace namespace: {config['mempalace_namespace']}")
    print(f"  Mission Control: {config['link_api']}")
    print("")
    print("Next steps:")
    print(f"  cd {config['repo_dir']}")
    print(f"  tfn poll --pull              # Check for template updates")
    print(f"  tfn link status --push       # Push squad status")
    print(f"  tfn memory log --task \"...\" --ran-on \"$(date -Iseconds)\" --result \"...\" --path \"...\"")
    return 0


def _pi_setup_repo(config: dict, repo_root: Path) -> bool:
    """Clone or fast-forward the task-force-null repo."""
    import subprocess
    repo_dir = Path(config["repo_dir"]).expanduser()

    if repo_dir.exists():
        # Fast-forward
        result = subprocess.run(
            ["git", "-C", str(repo_dir), "pull", "--ff-only"],
            capture_output=True, text=True
        )
        if result.returncode != 0:
            return False
    else:
        # Clone
        repo_dir.parent.mkdir(parents=True, exist_ok=True)
        result = subprocess.run(
            ["git", "clone", "https://github.com/ValoLoco/task-force-null.git", str(repo_dir)],
            capture_output=True, text=True
        )
        if result.returncode != 0:
            return False
    return True


def _pi_setup_squad_env(config: dict, repo_root: Path) -> tuple[bool, str]:
    """Write missions/<name>/squad.env with MemPalace and Link config."""
    from pathlib import Path
    repo_dir = Path(config["repo_dir"]).expanduser()
    mission_dir = repo_dir / "missions" / config["name"]
    mission_dir.mkdir(parents=True, exist_ok=True)

    env_file = mission_dir / "squad.env"
    content = f"""# TFN Pi Deployment - {config['name']}
# Generated by tfn pi-setup

# MemPalace (company second brain)
MEMPALACE_NAMESPACE={config['mempalace_namespace']}
MEMPALACE_DSN={config['mempalace_dsn']}

# TFN Link (Mission Control)
TFN_LINK_API={config['link_api']}
TFN_LINK_WS={config['link_ws']}

# Runtime
AUTONOMOUS_MODE=false
"""
    env_file.write_text(content)
    return True, f"Written to {env_file}"


def _pi_setup_brain_log(config: dict, repo_root: Path) -> tuple[bool, str]:
    """Copy brain-log script to the local scripts/ directory."""
    import shutil
    from pathlib import Path

    src = repo_root / "scripts" / "brain-log"
    if not src.exists():
        # Try workspace location
        src = Path("/workspace/second-brain/scripts/brain-log")

    if not src.exists():
        return False, "brain-log script not found in repo or workspace"

    dst_dir = Path(config["repo_dir"]).expanduser() / "scripts"
    dst_dir.mkdir(parents=True, exist_ok=True)
    dst = dst_dir / "brain-log"

    shutil.copy2(src, dst)
    dst.chmod(0o755)
    return True, f"Copied to {dst}"


def _pi_setup_test_mempalace(config: dict) -> tuple[bool, str]:
    """Test MemPalace connection via tfn memory status."""
    import subprocess
    from pathlib import Path

    repo_dir = Path(config["repo_dir"]).expanduser()
    tfn_script = repo_dir / "scripts" / "tfn.py"

    if not tfn_script.exists():
        return False, "tfn.py not found in repo"

    env = os.environ.copy()
    env["MEMPALACE_DSN"] = config["mempalace_dsn"]
    env["MEMPALACE_NAMESPACE"] = config["mempalace_namespace"]

    result = subprocess.run(
        [sys.executable, str(tfn_script), "memory", "status"],
        cwd=str(repo_dir),
        env=env,
        capture_output=True,
        text=True
    )

    if "brain-log script: FOUND" in result.stdout or "brain-search: FOUND" in result.stdout:
        return True, "MemPalace tools available"
    else:
        return False, "MemPalace tools not fully configured (brain-log/brain-search missing)"


def _pi_setup_link_handshake(config: dict) -> tuple[bool, str]:
    """Perform TFN Link handshake with Mission Control."""
    import subprocess
    from pathlib import Path

    repo_dir = Path(config["repo_dir"]).expanduser()
    tfn_script = repo_dir / "scripts" / "tfn.py"

    if not tfn_script.exists():
        return False, "tfn.py not found in repo"

    # Check if link module exists
    link_module = repo_dir / "scripts" / "tfn_link.py"
    if not link_module.exists():
        return True, "TFN Link module not yet implemented (skipped)"

    env = os.environ.copy()
    env["TFN_LINK_API"] = config["link_api"]
    env["TFN_LINK_WS"] = config["link_ws"]

    result = subprocess.run(
        [sys.executable, str(tfn_script), "link", "handshake", "--mission", config["name"]],
        cwd=str(repo_dir),
        env=env,
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        return True, "Handshake complete, token saved"
    else:
        return False, f"Handshake failed: {result.stderr[:200]}"


def _pi_setup_cron(config: dict) -> tuple[bool, str]:
    """Install cron jobs for poll, link status, AAR sync."""
    import subprocess
    from pathlib import Path

    repo_dir = Path(config["repo_dir"]).expanduser()
    tfn_bin = repo_dir / "scripts" / "tfn.py"
    python_bin = sys.executable

    cron_entries = [
        f"*/15 * * * * cd {repo_dir} && {python_bin} {tfn_bin} poll --pull >> {repo_dir}/logs/poll.log 2>&1",
        f"*/1 * * * * cd {repo_dir} && {python_bin} {tfn_bin} link status --push --mission {config['name']} >> {repo_dir}/logs/link.log 2>&1",
        f"*/5 * * * * cd {repo_dir} && {python_bin} {tfn_bin} link aars --push --mission {config['name']} >> {repo_dir}/logs/aars.log 2>&1",
    ]

    # Read current crontab
    result = subprocess.run(["crontab", "-l"], capture_output=True, text=True)
    current = result.stdout if result.returncode == 0 else ""

    # Remove existing TFN entries
    lines = [line for line in current.splitlines() if "tfn" not in line]

    # Add new entries
    lines.extend(cron_entries)

    # Write new crontab
    new_cron = "\n".join(lines) + "\n"
    proc = subprocess.run(["crontab", "-"], input=new_cron, text=True, capture_output=True)

    if proc.returncode == 0:
        return True, "Cron jobs installed (poll: 15min, status: 1min, AAR: 5min)"
    else:
        return False, f"Failed to install cron: {proc.stderr}"


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    cmd_map = {
        "version": cmd_version,
        "update": cmd_update,
        "doctor": cmd_doctor,
        "sync": cmd_sync,
        "autonomous": cmd_autonomous,
        "models": cmd_models,
        "deploy": cmd_deploy,
        "mission": cmd_mission,
        "toc": cmd_toc,
        "armory": cmd_armory,
        "cloud": cmd_cloud,
        "skill": cmd_skill,
        "config": cmd_config,
        "brain": cmd_brain,
        "watch": cmd_watch,
        "poll": cmd_poll,
        "provision": cmd_provision,
        "memory": cmd_memory,
        "pi-setup": cmd_pi_setup,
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
