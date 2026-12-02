#!/usr/bin/env python3
"""
Grok Bot Installer for Task Force Null Command
Run this to install the TFN Commander bot in Grok.
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

def run_cmd(cmd: list, cwd: Path = None) -> tuple[int, str, str]:
    """Run command and return (exit_code, stdout, stderr)."""
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd, timeout=120)
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "Command timed out"
    except Exception as e:
        return -1, "", str(e)

def check_tfn_installed() -> bool:
    """Check if TFN is installed and accessible."""
    # Check PATH
    for path in os.environ.get("PATH", "").split(":"):
        if (Path(path) / "tfn").exists():
            return True
    # Check common locations
    for loc in [
        Path.home() / ".local" / "bin" / "tfn",
        Path("/usr/local/bin/tfn"),
        Path("/opt/tfn/tfn"),
    ]:
        if loc.exists():
            return True
    return False

def install_tfn() -> bool:
    """Install TFN binary."""
    print("📦 Installing TFN...")
    
    # Try pip install first
    code, out, err = run_cmd([sys.executable, "-m", "pip", "install", "task-force-null"])
    if code == 0:
        print("✅ TFN installed via pip")
        return True
    
    # Try install script
    code, out, err = run_cmd(["curl", "-fsSL", "https://raw.githubusercontent.com/ValoLoco/task-force-null/main/install.sh"])
    if code == 0:
        code, out, err = run_cmd(["bash"], cwd=Path.cwd())
        if code == 0:
            print("✅ TFN installed via install.sh")
            return True
    
    print(f"❌ Failed to install TFN: {err}")
    return False

def create_grok_bot_config(bot_dir: Path) -> bool:
    """Create Grok bot configuration."""
    print("⚙️ Creating Grok bot configuration...")
    
    config = {
        "name": "Task Force Null Commander",
        "version": "0.3.0",
        "entry_point": "grok_entry.py",
        "manifest": "manifest.json",
        "requirements": [
            "python>=3.10",
            "task-force-null>=0.3.0"
        ],
        "auto_start": True,
        "standing_routines": [
            {"name": "TOC Status Check", "interval": "5m", "command": "tfn toc"},
            {"name": "Autonomous Loop", "interval": "30m", "command": "tfn autonomous"}
        ]
    }
    
    config_path = bot_dir / "grok_bot_config.json"
    try:
        with open(config_path, "w") as f:
            json.dump(config, f, indent=2)
        print(f"✅ Config created: {config_path}")
        return True
    except Exception as e:
        print(f"❌ Failed to create config: {e}")
        return False

def register_with_grok(bot_dir: Path) -> bool:
    """Register bot with Grok (placeholder - actual registration depends on Grok API)."""
    print("📝 Registering with Grok marketplace...")
    print("   Note: Actual Grok marketplace registration requires manual submission")
    print("   via the Grok developer portal at https://grok.x.ai/developers")
    return True

def main():
    print("🎯 Task Force Null Commander - Grok Bot Installer")
    print("=" * 50)
    
    bot_dir = Path(__file__).parent
    print(f"Bot directory: {bot_dir}")
    
    # Check/Install TFN
    if not check_tfn_installed():
        print("⚠️ TFN not found in PATH")
        if not install_tfn():
            print("❌ TFN installation failed. Please install manually:")
            print("   curl -fsSL https://raw.githubusercontent.com/ValoLoco/task-force-null/main/install.sh | bash")
            return 1
    else:
        print("✅ TFN found in PATH")
    
    # Verify TFN works
    code, out, err = run_cmd(["tfn", "version"])
    if code == 0:
        print(f"✅ TFN verified: {out.strip()}")
    else:
        print(f"❌ TFN verification failed: {err}")
        return 1
    
    # Create Grok bot config
    if not create_grok_bot_config(bot_dir):
        return 1
    
    # Register with Grok
    if not register_with_grok(bot_dir):
        return 1
    
    print("\n" + "=" * 50)
    print("✅ Grok Bot Installation Complete!")
    print("\nNext steps:")
    print("1. Submit bot to Grok marketplace:")
    print("   - Go to https://grok.x.ai/developers")
    print("   - Create new bot with manifest.json from this directory")
    print("2. Test locally:")
    print(f"   python {bot_dir}/grok_entry.py /tfn install")
    print("3. After marketplace approval, users can install with:")
    print("   /tfn install")
    print("\nFiles created:")
    print(f"  - {bot_dir}/manifest.json")
    print(f"  - {bot_dir}/grok_entry.py")
    print(f"  - {bot_dir}/grok_bot_config.json")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())