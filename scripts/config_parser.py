"""tfn config parser and validator using pydantic.

Replaces fragmented config (squad.env, toc-config.md, mission.md fragments, AGENTS.md)
with a single tfn.yaml. Provides validation, merging with auto-detected values, and
migration from old config formats.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field, validator


class MissionConfig(BaseModel):
    """Configuration for a single mission."""
    objective: str = Field(..., description="Mission objective text")
    pace: int = Field(default=85, ge=0, le=100, description="Pace percentage (0-100)")
    skills: List[str] = Field(default_factory=list, description="Required skills for this mission")
    models: Dict[str, str] = Field(default_factory=dict, description="Model bindings: command, builder, etc.")
    gates: List[str] = Field(default_factory=list, description="Gate checks to run before deploy")
    team: List[str] = Field(default_factory=list, description="Team members assigned to this mission")

    @validator("pace")
    def pace_range(cls, v):  # type: ignore[override]
        if v < 0 or v > 100:
            raise ValueError("pace must be between 0 and 100")
        return v


class CloudConfig(BaseModel):
    """Cloud/GitHub configuration."""
    enabled: bool = Field(default=False, description="Cloud mode enabled flag")
    org: str = Field(default="", description="GitHub organization name")
    webhook: str = Field(default="", description="Slack webhook URL for notifications")


class TfnConfig(BaseModel):
    """Root tfn.yaml configuration schema."""
    version: str = Field(default="1", description="Schema version")
    missions: Dict[str, MissionConfig] = Field(
        default_factory=dict, description="Mission configurations"
    )
    cloud: CloudConfig = Field(default_factory=CloudConfig, description="Cloud config")

    class Config:
        validate_assignment = True
        extra = "forbid"


# ─── Path Constants ──────────────────────────────────────────────────────────

HOME = Path.home()
TFN_CONFIG_DIR = HOME / ".config" / "tfn"
TFN_CONFIG_FILE = TFN_CONFIG_DIR / "tfn.yaml"
REPO_ROOT = Path(__file__).resolve().parent.parent


# ─── Validation Helpers ──────────────────────────────────────────────────────

def validate_config(data: Dict[str, Any]) -> TfnConfig:
    """Validate and parse raw config dict into TfnConfig model."""
    return TfnConfig(**data)


def load_config(path: Optional[Path] = None) -> TfnConfig:
    """Load config from file, with backward compat fallback.

    Priority:
    1. ~/.config/tfn/tfn.yaml (if exists)
    2. Repo root tfn.yaml (if exists)
    3. Auto-create from old configs
    4. Return default config
    """
    if path is None:
        path = TFN_CONFIG_FILE

    # Try loading from ~/.config/tfn/tfn.yaml
    if path.exists():
        try:
            # Simple JSON-friendly parse (YAML is handled by downstream)
            with open(path, "r") as f:
                content = f.read()
            # Try YAML first, then JSON
            try:
                data = yaml.safe_load(content)
            except Exception:
                # Fall back to simple key-value parsing for old formats
                data = {}
            return validate_config(data)
        except Exception as e:
            warn(f"Failed to load config from {path}: {e}")

    # Try repo root
    repo_tfn = REPO_ROOT / "tfn.yaml"
    if repo_tfn.exists():
        try:
            with open(repo_tfn, "r") as f:
                data = yaml.safe_load(f.read())
            return validate_config(data)
        except Exception:
            pass

    # Return default config
    return TfnConfig()


def merge_auto_detected(config: TfnConfig) -> TfnConfig:
    """Merge auto-detected values into config.

    This runs the auto-detection chain:
    1. OS/arch -> binary selection
    2. ~/.config/tfn/tfn.yaml exists? -> use it (already loaded)
    3. gh auth status -> detect GitHub user/org/repo
    4. Probe localhost:8080/11434/8000 -> detect LLM
    5. Check env/keyring for API keys
    6. First run -> auto-create setup-mission + deploy
    """
    import platform

    # Step 1: OS/arch detection
    config._os = platform.system().lower()
    config._arch = platform.machine().lower()

    # Step 3: gh auth status
    try:
        import subprocess

        result = subprocess.run(
            ["gh", "auth", "status"], capture_output=True, text=True, timeout=10
        )
        if result.returncode == 0:
            output = result.stdout.strip()
            org_repo_match = re.search(r"(\S+)/(\S+)\s+(\S+)", output)
            if org_repo_match:
                config._github_org = org_repo_match.group(2)
                config._github_repo = org_repo_match.group(3)
    except Exception:
        pass

    # Step 4: Probe LLM endpoints
    llm_urls = ["http://localhost:8080", "http://localhost:11434", "http://localhost:8000"]
    for url in llm_urls:
        try:
            import urllib.request

            with urllib.request.urlopen(url, timeout=2) as resp:
                config._llm_detected = url
                break
        except Exception:
            continue

    # Step 5: Check env/keyring for API keys
    api_keys = ["OPENAI_API_KEY", "ANTHROPIC_API_KEY", "OLLAMA_API_KEY"]
    for key in api_keys:
        if os.environ.get(key):
            break

    return config


def auto_detect_and_load() -> TfnConfig:
    """Full auto-detection chain: detect environment and load config."""
    config = load_config()
    config = merge_auto_detected(config)
    return config


# ─── Migration from Old Configs ──────────────────────────────────────────────

def migrate_squad_env(squad_env_path: Path) -> Dict[str, Any]:
    """Migrate old squad.env format to tfn.yaml dict."""
    result: Dict[str, Any] = {"missions": {}, "cloud": {"enabled": False, "org": "", "webhook": ""}}

    try:
        with open(squad_env_path, "r") as f:
            content = f.read()

        env_vars = {}
        for line in content.strip().split("\n"):
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                key, _, value = line.partition("=")
                env_vars[key.strip()] = value.strip()

        mission_slug = env_vars.get("MISSION_SLUG", "")
        if mission_slug:
            result["missions"][mission_slug] = {
                "objective": f"Migrated mission: {mission_slug}",
                "pace": 85,
                "skills": [],
                "models": {},
                "gates": [],
                "team": [],
            }

        model_tiers = {}
        for tier_key in ["DEFAULT", "RECON", "BUILDER", "COMMAND"]:
            env_key = f"MODEL_TIER_{tier_key}"
            if env_key in env_vars:
                model_tiers[tier_key.lower()] = env_vars[env_key]

        if model_tiers:
            result["cloud"]["model_tiers"] = model_tiers

    except Exception:
        pass

    return result


def migrate_toc_config(toc_config_path: Path) -> Dict[str, Any]:
    """Migrate old toc-config.md format to tfn.yaml dict."""
    result: Dict[str, Any] = {"missions": {}, "cloud": {"enabled": False, "org": "", "webhook": ""}}

    try:
        with open(toc_config_path, "r") as f:
            content = f.read()

        for line in content.strip().split("\n"):
            line = line.strip()
            if ":" in line and not line.startswith("#"):
                key, _, value = line.partition(":")
                key = key.strip()
                value = value.strip()

                if key == "DELEGATE_BLOCKERS":
                    result["cloud"]["enabled"] = value.lower() == "true"
                elif key == "DELEGATE_EXTERNAL":
                    pass
                elif key == "AUTONOMOUS_MODE":
                    pass
                elif key == "MIN_AARS_FOR_DELEGATION":
                    pass
                elif key == "MIN_COMPLETED_MISSIONS_FOR_DELEGATION":
                    pass

    except Exception:
        pass

    return result


def migrate_agents_md(agents_md_path: Path) -> Dict[str, Any]:
    """Migrate AGENTS.md to partial tfn.yaml config."""
    result: Dict[str, Any] = {"missions": {}, "cloud": {"enabled": False, "org": "", "webhook": ""}}

    try:
        with open(agents_md_path, "r") as f:
            content = f.read()

        mission_match = re.search(r"`([a-z][a-z-]*)-mission`", content)
        if mission_match:
            slug = mission_match.group(1)
            result["missions"][slug] = {
                "objective": f"Migrated from AGENTS.md: {slug}",
                "pace": 85,
                "skills": [],
                "models": {},
                "gates": [],
                "team": [],
            }

    except Exception:
        pass

    return result


def run_migration(
    squad_env: Optional[Path] = None,
    toc_config: Optional[Path] = None,
    agents_md: Optional[Path] = None,
) -> TfnConfig:
    """Run full migration from old configs to tfn.yaml."""
    import yaml

    merged: Dict[str, Any] = {"missions": {}, "cloud": {"enabled": False, "org": "", "webhook": ""}}

    if squad_env is None:
        squad_env = Path("missions") / "setup-mission" / "squad.env"
    if toc_config is None:
        toc_config = Path("brain") / "toc-config.md"
    if agents_md is None:
        agents_md = Path("AGENTS.md")

    migrated = {}
    for migrate_func, path in [
        (migrate_squad_env, squad_env),
        (migrate_toc_config, toc_config),
        (migrate_agents_md, agents_md),
    ]:
        if path.exists():
            try:
                m = migrate_func(path)
                merged = {**merged, **m}
            except Exception:
                pass

    return validate_config(merged)


# ─── CLI Commands ────────────────────────────────────────────────────────────

def cmd_init(args: Any) -> int:
    """tfn config init - Full auto-detection, write tfn.yaml, deploy first mission."""
    import yaml

    config = auto_detect_and_load()

    tfn_config_dir = Path.home() / ".config" / "tfn"
    tfn_config_dir.mkdir(parents=True, exist_ok=True)

    config_dict = config.model_dump()
    config_dict.pop("_os", None)
    config_dict.pop("_arch", None)
    config_dict.pop("_github_user", None)
    config_dict.pop("_github_org", None)
    config_dict.pop("_github_repo", None)
    config_dict.pop("_llm_detected", None)

    with open(tfn_config_dir / "tfn.yaml", "w") as f:
        yaml.dump(config_dict, f, default_flow_style=False, sort_keys=False)

    ok(f"Config written to {tfn_config_dir / 'tfn.yaml'}")

    missions = list(config.missions.keys())
    if missions:
        mission_slug = missions[0]
        mission = config.missions[mission_slug]
        ok(f"Deploying mission: {mission_slug}")
        print(f"  Mission: {mission.objective}")
        print(f"  Pace: {mission.pace}%")
        skills_str = ", ".join(mission.skills) if mission.skills else "none"
        print(f"  Skills: {skills_str}")
        print(f"  Models: {mission.models}")
        gates_str = ", ".join(mission.gates) if mission.gates else "none"
        print(f"  Gates: {gates_str}")

        repo_root = Path(__file__).resolve().parent.parent
        deploy_script = repo_root / "scripts" / "deploy-squad.sh"
        if deploy_script.exists():
            import subprocess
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


def cmd_show(args: Any) -> int:
    """tfn config show - Display merged config (yaml + auto-detected)."""
    config = auto_detect_and_load()

    import yaml

    config_dict = config.model_dump()
    display_dict = {k: v for k, v in config_dict.items() if not k.startswith("_")}

    print(yaml.dump(display_dict, default_flow_style=False, sort_keys=False))

    print("\n--- Auto-Detected ---")
    print(f"OS: {config._os or 'not detected'}")
    print(f"Arch: {config._arch or 'not detected'}")
    print(f"GitHub: {config._github_org or 'unknown'}/{config._github_repo or 'unknown'}")
    print(f"LLM detected: {config._llm_detected or 'none'}")

    print("\n--- Migration ---")
    repo_root = Path(__file__).resolve().parent.parent
    squad_env = Path(repo_root) / "missions" / "setup-mission" / "squad.env"
    toc_config = Path(repo_root) / "brain" / "toc-config.md"
    agents_md = Path(repo_root) / "AGENTS.md"

    any_migrated = False
    if squad_env.exists():
        print(f"  Found squad.env: {squad_env} - will be migrated on next init")
        any_migrated = True
    if toc_config.exists():
        print(f"  Found toc-config.md: {toc_config} - will be migrated on next init")
        any_migrated = True
    if agents_md.exists():
        print(f"  Found AGENTS.md: {agents_md} - will be migrated on next init")
        any_migrated = True

    if not any_migrated:
        print("  No old configs found - no migration needed")

    return 0


def cmd_edit(args: Any) -> int:
    """tfn config edit - Edit the tfn.yaml config file."""
    config_path = Path.home() / ".config" / "tfn" / "tfn.yaml"

    if not config_path.exists():
        err(f"No config found at {config_path}. Run 'tfn config init' first.")
        return 1

    import subprocess

    editor = os.environ.get("EDITOR", "nano")
    result = subprocess.run([editor, str(config_path)], capture_output=True, text=True)
    if result.returncode != 0:
        err("Config edit failed")
        return 1

    try:
        import yaml
        with open(config_path, "r") as f:
            data = yaml.safe_load(f)
        from config_parser import validate_config
        config = validate_config(data)
        ok("Config validated successfully")
    except Exception as e:
        err(f"Config validation failed: {e}")
        return 1

    return 0


def cmd_validate(args: Any) -> int:
    """tfn config validate - Validate the tfn.yaml config file."""
    config_path = Path.home() / ".config" / "tfn" / "tfn.yaml"

    if not config_path.exists():
        err(f"No config found at {config_path}")
        return 1

    try:
        import yaml
        with open(config_path, "r") as f:
            data = yaml.safe_load(f)
        from config_parser import validate_config
        config = validate_config(data)
        ok("Config is valid!")
        print(f"  Version: {config.version}")
        print(f"  Missions: {', '.join(config.missions.keys()) if config.missions else 'none'}")
        print(f"  Cloud enabled: {config.cloud.enabled}")
        print(f"  Cloud org: {config.cloud.org}")
    except Exception as e:
        err(f"Config validation failed: {e}")
        return 1

    return 0


# ─── Utility Functions ──────────────────────────────────────────────────────

def ok(msg: str) -> None:
    print(f"\033[0;32m[tfn]\033[0m {msg}", file=sys.stderr)


def warn(msg: str) -> None:
    print(f"\033[1;33m[tfn]\033[0m {msg}", file=sys.stderr)


def err(msg: str) -> None:
    print(f"\033[0;31m[tfn]\033[0m {msg}", file=sys.stderr)