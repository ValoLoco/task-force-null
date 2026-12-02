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


# ─── Brain Sync: universal multi-provider user data sync ──────────────────────

# Supported providers
PROVIDERS = {
    "github": "GitHub",
    "gitlab": "GitLab",
    "forgejo": "Forgejo",
    "gitea": "Gitea",
    "ssh": "Generic SSH",
    "http": "Generic HTTP(S)",
    "local": "Local filesystem",
}

def _get_timestamp() -> str:
    from datetime import datetime, timezone
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

# Brain directories that are user-owned and should sync to remote
BRAIN_DIRS = ["brain", "missions"]
BRAIN_FILES = ["squad.env", "tfn.yaml"]

BRAIN_CONFIG_FILE = "brain/sync-config.json"


def _run_git(args: list[str], cwd=None) -> tuple[int, str, str]:
    """Run a git command and return exit code, stdout, stderr."""
    import subprocess
    try:
        result = subprocess.run(["git"] + args, capture_output=True, text=True, cwd=cwd)
        return result.returncode, result.stdout.strip(), result.stderr.strip()
    except FileNotFoundError:
        return 1, "", "git not found"


def _load_brain_config(repo_root) -> dict:
    """Load brain sync configuration from brain/sync-config.json."""
    import json
    config_file = repo_root / BRAIN_CONFIG_FILE
    if config_file.exists():
        try:
            with open(config_file) as f:
                return json.load(f)
        except Exception:
            pass
    return {"remotes": [], "default_remote": None, "auto_push": False, "encrypt": False}


def _save_brain_config(repo_root, config: dict) -> None:
    """Save brain sync configuration."""
    import json
    config_dir = repo_root / "brain"
    config_dir.mkdir(exist_ok=True)
    config_file = config_dir / "sync-config.json"
    with open(config_file, "w") as f:
        json.dump(config, f, indent=2)


def _get_remote_url(config: dict, name: str = None) -> str | None:
    """Get remote URL by name, or default remote if name not specified."""
    remotes = config.get("remotes", [])
    if not remotes:
        return None
    if name:
        for r in remotes:
            if r.get("name") == name:
                return r.get("url")
        return None
    default = config.get("default_remote")
    if default:
        for r in remotes:
            if r.get("name") == default:
                return r.get("url")
    return remotes[0].get("url") if remotes else None


def _normalize_provider_url(url: str) -> tuple[str, str]:
    """Detect provider type from URL and return (provider, cleaned_url)."""
    url = url.strip().rstrip("/")
    lower = url.lower()
    if "github.com" in lower:
        return "github", url
    if "gitlab.com" in lower:
        return "gitlab", url
    if "forgejo.org" in lower or "forgejo" in lower:
        return "forgejo", url
    if "gitea.com" in lower or "gitea" in lower:
        return "gitea", url
    if url.startswith("git@") or url.startswith("ssh://"):
        return "ssh", url
    if url.startswith("http://") or url.startswith("https://"):
        return "http", url
    if url.startswith("/") or url.startswith("./") or url.startswith("../"):
        return "local", url
    return "generic", url


def cmd_brain_remote_add(args: argparse.Namespace) -> int:
    """Add a brain sync remote (GitHub, GitLab, Forgejo, Gitea, SSH, HTTP, local)."""
    repo_root = get_repo_root()
    config = _load_brain_config(repo_root)

    name = args.name
    url = args.url
    provider = args.provider

    if not name or not url:
        err("Usage: tfn brain remote add <name> <url> [--provider github|gitlab|forgejo|gitea|ssh|http|local]")
        return 1

    # Auto-detect provider if not specified
    if not provider or provider == "auto":
        provider, cleaned_url = _normalize_provider_url(url)
    else:
        cleaned_url = url

    # Check for duplicate name
    for r in config.get("remotes", []):
        if r.get("name") == name:
            err(f"Remote '{name}' already exists. Use 'tfn brain remote set-url {name} <url>' to change it.")
            return 1

    remote_entry = {
        "name": name,
        "url": cleaned_url,
        "provider": provider,
        "added": _get_timestamp(),
    }
    config.setdefault("remotes", []).append(remote_entry)

    # Set as default if it's the first one
    if not config.get("default_remote"):
        config["default_remote"] = name

    _save_brain_config(repo_root, config)

    # Add as git remote
    rc, out, err_msg = _run_git(["remote", "add", name, cleaned_url], cwd=repo_root)
    if rc != 0:
        if "already exists" in err_msg:
            _run_git(["remote", "set-url", name, cleaned_url], cwd=repo_root)
        else:
            err(f"Git warning: {err_msg}")

    ok(f"Brain remote '{name}' added ({provider}): {cleaned_url}")
    info(f"Set as default: {config['default_remote'] == name}")
    info("Next: tfn brain push")
    return 0


def cmd_brain_remote_list(args: argparse.Namespace) -> int:
    """List configured brain sync remotes."""
    repo_root = get_repo_root()
    config = _load_brain_config(repo_root)
    remotes = config.get("remotes", [])
    default = config.get("default_remote")

    if not remotes:
        print("No brain remotes configured.")
        print("Add one: tfn brain remote add myfork https://github.com/YOURUSER/task-force-null.git")
        return 0

    print("\n🧠 Brain Sync Remotes\n")
    print(f"{'Name':<20} {'Provider':<15} {'URL':<50} {'Default':<8}")
    print("-" * 95)
    for r in remotes:
        name = r.get("name", "")
        provider = r.get("provider", "unknown")
        url = r.get("url", "")
        is_default = "✓" if name == default else ""
        print(f"{name:<20} {provider:<15} {url:<50} {is_default:<8}")
    print()
    return 0


def cmd_brain_remote_set_url(args: argparse.Namespace) -> int:
    """Change the URL of an existing brain remote."""
    repo_root = get_repo_root()
    config = _load_brain_config(repo_root)

    name = args.name
    url = args.url

    if not name or not url:
        err("Usage: tfn brain remote set-url <name> <url>")
        return 1

    provider, cleaned_url = _normalize_provider_url(url)
    found = False
    for r in config.get("remotes", []):
        if r.get("name") == name:
            r["url"] = cleaned_url
            r["provider"] = provider
            r["updated"] = _get_timestamp()
            found = True
            break

    if not found:
        err(f"Remote '{name}' not found.")
        return 1

    _save_brain_config(repo_root, config)

    # Update git remote
    rc, out, err_msg = _run_git(["remote", "set-url", name, cleaned_url], cwd=repo_root)
    if rc != 0:
        err(f"Git warning: {err_msg}")

    ok(f"Remote '{name}' updated: {cleaned_url}")
    return 0


def cmd_brain_remote_remove(args: argparse.Namespace) -> int:
    """Remove a brain sync remote."""
    repo_root = get_repo_root()
    config = _load_brain_config(repo_root)

    name = args.name
    if not name:
        err("Usage: tfn brain remote remove <name>")
        return 1

    remotes = config.get("remotes", [])
    config["remotes"] = [r for r in remotes if r.get("name") != name]
    if config.get("default_remote") == name:
        config["default_remote"] = config["remotes"][0]["name"] if config["remotes"] else None

    _save_brain_config(repo_root, config)

    # Remove git remote
    _run_git(["remote", "remove", name], cwd=repo_root)

    ok(f"Remote '{name}' removed")
    return 0


def cmd_brain_remote_default(args: argparse.Namespace) -> int:
    """Set the default brain sync remote."""
    repo_root = get_repo_root()
    config = _load_brain_config(repo_root)

    name = args.name
    if not name:
        err("Usage: tfn brain remote default <name>")
        return 1

    remotes = config.get("remotes", [])
    if not any(r.get("name") == name for r in remotes):
        err(f"Remote '{name}' not found.")
        return 1

    config["default_remote"] = name
    _save_brain_config(repo_root, config)
    ok(f"Default remote set to: {name}")
    return 0


def cmd_brain_config(args: argparse.Namespace) -> int:
    """Configure brain sync options (auto-push, encrypt, etc.)."""
    repo_root = get_repo_root()
    config = _load_brain_config(repo_root)

    key = args.key
    value = args.value

    if not key:
        # Show current config
        print("\n🧠 Brain Sync Config\n")
        for k, v in config.items():
            if k == "remotes":
                print(f"  remotes: {len(v)} configured")
            else:
                print(f"  {k}: {v}")
        print()
        return 0

    if key == "auto-push":
        config["auto_push"] = str(value).lower() in ("true", "1", "yes", "on")
    elif key == "encrypt":
        config["encrypt"] = str(value).lower() in ("true", "1", "yes", "on")
    else:
        err(f"Unknown config key: {key}")
        info("Available keys: auto-push, encrypt")
        return 1

    _save_brain_config(repo_root, config)
    ok(f"Config updated: {key} = {config[key]}")
    return 0


def _get_git_remote_name(config: dict, name: str = None) -> str:
    """Resolve a remote name to use with git commands."""
    if name:
        return name
    return config.get("default_remote", "origin")


def cmd_brain_push(args: argparse.Namespace) -> int:
    """Push local brain (brain/, missions/, etc.) to configured remote."""
    repo_root = get_repo_root()
    config = _load_brain_config(repo_root)

    remote_name = args.remote or _get_git_remote_name(config)
    if not remote_name:
        err("No remote configured. Add one: tfn brain remote add <name> <url>")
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

    # Push to remote
    rc, out, err_msg = _run_git(["push", remote_name, "HEAD:main"], cwd=repo_root)
    if rc != 0:
        err(f"Failed to push to remote '{remote_name}': {err_msg}")
        info(f"Try: tfn brain pull --remote {remote_name} first to merge remote changes")
        return 1

    remote_url = _get_remote_url(config, remote_name)
    ok(f"Brain pushed to '{remote_name}': {remote_url}")
    return 0


def cmd_brain_pull(args: argparse.Namespace) -> int:
    """Pull latest from remote brain into local."""
    repo_root = get_repo_root()
    config = _load_brain_config(repo_root)

    remote_name = args.remote or _get_git_remote_name(config)
    if not remote_name:
        err("No remote configured. Add one: tfn brain remote add <name> <url>")
        return 1

    rc, out, err_msg = _run_git(["pull", "--rebase", remote_name, "main"], cwd=repo_root)
    if rc != 0:
        err(f"Failed to pull from remote '{remote_name}': {err_msg}")
        return 1

    ok(f"Brain pulled from '{remote_name}'")
    return 0


def cmd_brain_status(args: argparse.Namespace) -> int:
    """Show sync status between local, remote, and upstream."""
    repo_root = get_repo_root()
    config = _load_brain_config(repo_root)
    remotes = config.get("remotes", [])
    default = config.get("default_remote")

    print("\n🧠 Brain Sync Status\n")
    print("  Local repo:", repo_root)
    print(f"  Auto-push: {'enabled' if config.get('auto_push') else 'disabled'}")
    print(f"  Encrypt:   {'enabled' if config.get('encrypt') else 'disabled'}")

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

    print(f"\n  Remotes ({len(remotes)}):")
    for r in remotes:
        name = r.get("name", "")
        provider = r.get("provider", "unknown")
        url = r.get("url", "")
        is_default = " (default)" if name == default else ""
        print(f"    {name} [{provider}]: {url}{is_default}")

        # Try to compare with remote
        rc_branch, branch, _ = _run_git(["rev-parse", "--abbrev-ref", "HEAD"], cwd=repo_root)
        if rc_branch == 0:
            rc_ahead, ahead_behind, _ = _run_git(
                ["rev-list", "--count", "--left-right", f"{branch.strip()}...{name}/main"], cwd=repo_root
            )
            if rc_ahead == 0:
                left, right = ahead_behind.split("\t")
                print(f"        Ahead: {left} | Behind: {right}")

    # Upstream status
    try:
        result = subprocess.run(["git", "remote", "get-url", "upstream"], capture_output=True, text=True, cwd=repo_root)
        if result.returncode == 0:
            print(f"\n  Upstream: {result.stdout.strip()}")
    except Exception:
        pass

    print()
    return 0


def cmd_brain_wizard(args: argparse.Namespace) -> int:
    """Interactive wizard to set up brain sync."""
    import subprocess

    repo_root = get_repo_root()
    config = _load_brain_config(repo_root)

    print("\n🧠 Brain Sync Setup Wizard\n")
    print("This will help you connect your local TFN brain to a remote Git host.")
    print("Your brain (brain/, missions/, squad.env) stays yours — it syncs to")
    print("a remote of your choice: GitHub, GitLab, Forgejo, Gitea, SSH, HTTP, or local.\n")

    print("Available providers:")
    for key, label in PROVIDERS.items():
        print(f"  {key:<10} {label}")
    print()

    # Get remote name
    name = input("Remote name (e.g., myfork, origin, backup): ").strip()
    if not name:
        err("Remote name is required")
        return 1

    # Check duplicate
    for r in config.get("remotes", []):
        if r.get("name") == name:
            err(f"Remote '{name}' already exists.")
            return 1

    # Get provider
    provider_input = input("Provider [auto-detect]: ").strip() or "auto"

    # Get URL
    url = input("Remote URL (e.g. https://github.com/YOURUSER/task-force-null.git): ").strip()
    if not url:
        err("Remote URL is required")
        return 1

    # Auto-detect provider
    if provider_input == "auto":
        provider, cleaned_url = _normalize_provider_url(url)
    else:
        provider = provider_input
        cleaned_url = url

    print(f"\nDetected provider: {provider}")
    print(f"URL: {cleaned_url}")
    print(f"Will be set as default: yes")

    confirm = input("\nConfirm? [y/N]: ").strip().lower()
    if confirm != "y":
        err("Cancelled")
        return 1

    # Add remote
    remote_entry = {
        "name": name,
        "url": cleaned_url,
        "provider": provider,
        "added": _get_timestamp(),
    }
    config.setdefault("remotes", []).append(remote_entry)
    config["default_remote"] = name
    config.setdefault("auto_push", False)
    config.setdefault("encrypt", False)

    _save_brain_config(repo_root, config)

    # Add git remote
    rc, out, err_msg = _run_git(["remote", "add", name, cleaned_url], cwd=repo_root)
    if rc != 0 and "already exists" in err_msg:
        _run_git(["remote", "set-url", name, cleaned_url], cwd=repo_root)

    ok(f"Brain remote '{name}' configured ({provider})")
    info("Next steps:")
    print("  1. tfn brain push     - push your brain to the remote")
    print("  2. tfn brain pull     - pull remote changes to local")
    print("  3. tfn brain status   - check sync status")
    print()
    return 0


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
    elif subcmd == "remote":
        return cmd_brain_remote(args)
    elif subcmd == "config":
        return cmd_brain_config(args)
    elif subcmd == "wizard":
        return cmd_brain_wizard(args)
    else:
        err(f"Unknown brain subcommand: {subcmd}")
        return 1


def cmd_brain_remote(args: argparse.Namespace) -> int:
    """Handle brain remote subcommands."""
    subcmd = args.remote_subcmd
    if subcmd == "add":
        return cmd_brain_remote_add(args)
    elif subcmd == "list":
        return cmd_brain_remote_list(args)
    elif subcmd == "set-url":
        return cmd_brain_remote_set_url(args)
    elif subcmd == "remove":
        return cmd_brain_remote_remove(args)
    elif subcmd == "default":
        return cmd_brain_remote_default(args)
    else:
        err(f"Unknown remote subcommand: {subcmd}")
        return 1


def cmd_brain_connect(args: argparse.Namespace) -> int:
    """Connect this repo to a remote (legacy single-remote, kept for compatibility)."""
    repo_root = get_repo_root()
    config = _load_brain_config(repo_root)

    fork_url = args.fork_url
    if not fork_url:
        err("Please provide a remote URL: tfn brain connect https://github.com/YOURUSER/task-force-null.git")
        return 1

    # Use wizard logic but non-interactive
    name = args.name or "origin"
    provider, cleaned_url = _normalize_provider_url(fork_url)

    for r in config.get("remotes", []):
        if r.get("name") == name:
            err(f"Remote '{name}' already exists.")
            return 1

    remote_entry = {
        "name": name,
        "url": cleaned_url,
        "provider": provider,
        "added": _get_timestamp(),
    }
    config.setdefault("remotes", []).append(remote_entry)
    if not config.get("default_remote"):
        config["default_remote"] = name
    _save_brain_config(repo_root, config)

    rc, out, err_msg = _run_git(["remote", "add", name, cleaned_url], cwd=repo_root)
    if rc != 0 and "already exists" in err_msg:
        _run_git(["remote", "set-url", name, cleaned_url], cwd=repo_root)

    ok(f"Remote '{name}' added ({provider}): {cleaned_url}")
    info("Next: tfn brain push")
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
    else:
        print("[tfn] Usage: tfn mission [add|upgrade|list] ...")
        print("  tfn mission add @tfn/mission-api-integration[@1.2.0]")
        print("  tfn mission upgrade")
        print("  tfn mission list [--outdated]")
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
    p_mission_install = p_mission_sub.add_parser("install", help="Install a mission")
    p_mission_install.add_argument("reference", help="Creator/mission reference (e.g. @creator/mission or slug)")
    p_mission_install.add_argument("--pay", required=True, help="Amount to pay in USD")

    # toc
    p_toc = subparsers.add_parser("toc", help="Tactical Operations Center dashboard")
    p_toc.add_argument("args", nargs=argparse.REMAINDER, help="Arguments passed to toc.sh")

    # armory
    p_armory = subparsers.add_parser("armory", help="Armory catalog")
    p_armory.add_argument("subcmd", help="Subcommand (list, search, info, sync)")
    p_armory.add_argument("args", nargs=argparse.REMAINDER, help="Additional arguments")

    # cloud
    p_cloud = subparsers.add_parser("cloud", help="Cloud mode management (OAuth, status, logout, notify)")
    p_cloud.add_argument("subcmd", choices=["login", "status", "logout", "notify"], help="Cloud subcommand")

    # config
    p_config = subparsers.add_parser("config", help="Configuration management (init/show/edit/validate)")
    p_config_sub = p_config.add_subparsers(dest="config_subcmd", required=True)

    p_config_sub.add_parser("init", help="Full auto-detection, write tfn.yaml, deploy first mission")
    p_config_sub.add_parser("show", help="Display merged config (yaml + auto-detected)")
    p_config_sub.add_parser("edit", help="Edit the tfn.yaml config file")
    p_config_sub.add_parser("validate", help="Validate the tfn.yaml config file")

    # brain
    p_brain = subparsers.add_parser("brain", help="Brain sync to user's remote (GitHub, GitLab, Forgejo, Gitea, SSH, HTTP, local)")
    p_brain_sub = p_brain.add_subparsers(dest="brain_subcmd", required=True)

    # brain connect
    p_brain_connect = p_brain_sub.add_parser("connect", help="Connect to a remote (legacy)")
    p_brain_connect.add_argument("fork_url", help="Remote URL (e.g. https://github.com/YOURUSER/task-force-null.git)")
    p_brain_connect.add_argument("--name", "-n", default="origin", help="Remote name (default: origin)")

    # brain remote
    p_brain_remote = p_brain_sub.add_parser("remote", help="Manage brain sync remotes")
    p_brain_remote_sub = p_brain_remote.add_subparsers(dest="remote_subcmd", required=True)

    p_brain_remote_add = p_brain_remote_sub.add_parser("add", help="Add a brain sync remote")
    p_brain_remote_add.add_argument("name", help="Remote name (e.g. myfork, backup)")
    p_brain_remote_add.add_argument("url", help="Remote URL")
    p_brain_remote_add.add_argument("--provider", "-p", default="auto", choices=["auto", "github", "gitlab", "forgejo", "gitea", "ssh", "http", "local"], help="Provider type (default: auto-detect)")

    p_brain_remote_sub.add_parser("list", help="List configured brain remotes")

    p_brain_remote_set_url = p_brain_remote_sub.add_parser("set-url", help="Change remote URL")
    p_brain_remote_set_url.add_argument("name", help="Remote name")
    p_brain_remote_set_url.add_argument("url", help="New remote URL")

    p_brain_remote_sub.add_parser("remove", help="Remove a brain remote").add_argument("name", help="Remote name")

    p_brain_remote_sub.add_parser("default", help="Set default remote").add_argument("name", help="Remote name")

    # brain config
    p_brain_config = p_brain_sub.add_parser("config", help="Configure brain sync options")
    p_brain_config.add_argument("key", nargs="?", help="Config key (auto-push, encrypt)")
    p_brain_config.add_argument("value", nargs="?", help="Config value")

    # brain subcommands
    p_brain_sub.add_parser("push", help="Push local brain to remote").add_argument("--remote", "-r", help="Remote name (uses default if not specified)")

    p_brain_sub.add_parser("pull", help="Pull latest from remote").add_argument("--remote", "-r", help="Remote name (uses default if not specified)")

    p_brain_sub.add_parser("status", help="Show sync status vs remote and upstream").add_argument("--remote", "-r", help="Remote name (uses default if not specified)")

    p_brain_sub.add_parser("wizard", help="Interactive setup wizard")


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

    return parser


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
        "skill": cmd_skill,
        "config": cmd_config,
        "brain": cmd_brain,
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
