#!/usr/bin/env python3
"""Validate TFN Mission Package Format"""

import sys
import json
import yaml
from pathlib import Path

REQUIRED_FILES = ["package.json", "mission.yaml", "intel.md", "board.md", "squad.env.tmpl"]
TFN_METADATA_KEYS = ["mission_type", "pace", "min_operators", "max_operators", "skills", "models", "gates", "estimated_hours"]

def validate(pkg_path: Path) -> tuple[bool, list[str]]:
    errors = []
    
    # Check required files exist
    for f in REQUIRED_FILES:
        if not (pkg_path / f).exists():
            errors.append(f"Missing required file: {f}")
    
    if errors:
        return False, errors
    
    # Validate package.json
    try:
        pkg = json.loads((pkg_path / "package.json").read_text())
        if not pkg.get("name", "").startswith("@valoloco/mission-"):
            errors.append("package.json name must start with @valoloco/mission-")
        if "tfn" not in pkg:
            errors.append("package.json missing tfn metadata object")
        else:
            for key in TFN_METADATA_KEYS:
                if key not in pkg["tfn"]:
                    errors.append(f"tfn metadata missing required key: {key}")
    except Exception as e:
        errors.append(f"package.json invalid: {e}")
    
    # Validate mission.yaml
    try:
        mission = yaml.safe_load((pkg_path / "mission.yaml").read_text())
        required_mission = ["objective", "pace", "skills", "models", "gates", "min_operators", "max_operators", "estimated_hours", "mission_type"]
        for key in required_mission:
            if key not in mission:
                errors.append(f"mission.yaml missing required key: {key}")
    except Exception as e:
        errors.append(f"mission.yaml invalid: {e}")
    
    # Validate intel.md has frontmatter
    intel = (pkg_path / "intel.md").read_text()
    if not intel.startswith("---"):
        errors.append("intel.md missing frontmatter")
    
    # Validate board.md has task table
    board = (pkg_path / "board.md").read_text()
    if "| ID |" not in board:
        errors.append("board.md missing task table")
    
    # Validate squad.env.tmpl has model bindings
    env = (pkg_path / "squad.env.tmpl").read_text()
    if "MODEL_BIND_" not in env:
        errors.append("squad.env.tmpl missing MODEL_BIND_ variables")
    
    return len(errors) == 0, errors

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: validate_mission_package.py <package-path>")
        sys.exit(1)
    
    ok, errors = validate(Path(sys.argv[1]))
    if ok:
        print("✅ Package valid")
        sys.exit(0)
    else:
        print("❌ Package invalid:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
