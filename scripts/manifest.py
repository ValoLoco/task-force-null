#!/usr/bin/env python3
"""Write template/manifest.json: surface fingerprints and change tracking."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess  # nosec
import sys
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPO_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = REPO_ROOT / "template" / "manifest.json"
VERSION_PATH = REPO_ROOT / "VERSION"

SKIP_DIR_NAMES = {
    ".git",
    "__pycache__",
    "node_modules",
    "target",
    "build",
    "dist",
    "sandbox",
    ".cursor",
}

SKIP_PATH_PARTS = {
    ("armory", "ecc"),
    ("missions", "field-manual-vault", "md"),
}

OPERATOR_SLUGS: tuple[str, ...] = (
    "command",
    "lead",
    "recon",
    "builder",
    "medic-qa",
    "comms",
)


def operator_avatar_relpaths() -> list[str]:
    return [f"assets/operators/{slug}.png" for slug in OPERATOR_SLUGS]


SURFACE_ROOTS: dict[str, list[str]] = {
    "profiles": ["profiles"],
    "playbooks": ["brain/playbooks"],
    "skills": ["brain/skill-genome.json", "scripts/skill-genome.py"],
    "scripts": ["scripts"],
    "missions": ["missions"],
    "armory": ["armory/catalog.json", "armory/ecc/PINNED_SHA", "armory/repos"],
    "vault": ["scripts/vault-install.sh", "missions/field-manual-vault"],
    "toc": [
        "scripts/toc.sh",
        "scripts/toc_lib.py",
        "scripts/toc_config.py",
        "scripts/toc_mission.py",
        "scripts/toc_state.py",
        "scripts/toc_render.py",
        "scripts/toc_actions.py",
        "scripts/toc-web.py",
        "brain/toc-config.md",
    ],
    "docs": ["harnesses", "AGENTS.md", "README.md", "VERSION"],
    "avatars": ["assets/operators"],
}


def repo_root() -> Path:
    return REPO_ROOT


def _should_skip(rel: Path) -> bool:
    parts = rel.parts
    for i in range(len(parts)):
        if parts[i] in SKIP_DIR_NAMES:
            return True
    for skip in SKIP_PATH_PARTS:
        if len(parts) >= len(skip) and parts[: len(skip)] == skip:
            return True
    if rel.parts and rel.parts[0] == "template":
        return True
    return False


def iter_surface_files(surface: str) -> list[Path]:
    roots = SURFACE_ROOTS.get(surface, [])
    found: list[Path] = []
    for root_rel in roots:
        root = REPO_ROOT / root_rel
        if root.is_file():
            if not _should_skip(Path(root_rel)):
                found.append(root)
            continue
        if not root.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(root):
            dirnames[:] = [d for d in dirnames if d not in SKIP_DIR_NAMES]
            for name in filenames:
                full = Path(dirpath) / name
                rel = full.relative_to(REPO_ROOT)
                if _should_skip(rel):
                    continue
                if surface == "scripts" and "vscode-extension" in rel.parts:
                    if "node_modules" in rel.parts:
                        continue
                found.append(full)
    found.sort(key=lambda p: str(p.relative_to(REPO_ROOT)).replace(os.sep, "/"))
    return found


def fingerprint_surface(surface: str) -> str:
    h = hashlib.sha256()
    for path in iter_surface_files(surface):
        rel = path.relative_to(REPO_ROOT).as_posix().encode("utf-8")
        h.update(rel)
        h.update(b"\0")
        try:
            data = path.read_bytes()
        except OSError:
            data = b""
        h.update(hashlib.sha256(data).digest())
    return h.hexdigest()


def compute_surfaces_state() -> dict[str, str]:
    return {name: fingerprint_surface(name) for name in sorted(SURFACE_ROOTS.keys())}


def compute_content_hash(surface_fps: dict[str, str]) -> str:
    h = hashlib.sha256()
    for name in sorted(surface_fps.keys()):
        h.update(f"{name}:{surface_fps[name]}\n".encode("utf-8"))
    return h.hexdigest()[:12]


STATE_PATH = MANIFEST_PATH.parent / ".manifest-state.json"


def load_previous_state() -> dict | None:
    if not STATE_PATH.is_file():
        return None
    try:
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def changed_surface_names(
    prev: dict | None, surface_fps: dict[str, str], new_hash: str
) -> list[str]:
    if prev is None:
        return []
    if prev.get("hash") == new_hash:
        return []
    changed: list[str] = []
    prev_fps = prev.get("surface_fps") or {}
    for name in sorted(surface_fps.keys()):
        if prev_fps.get(name) != surface_fps[name]:
            changed.append(name)
    return changed


def madrid_now_iso() -> str:
    return datetime.now(ZoneInfo("Europe/Madrid")).isoformat(timespec="seconds")


def read_version() -> str:
    if VERSION_PATH.is_file():
        return VERSION_PATH.read_text(encoding="utf-8").strip()
    return "dev"


def git_short_head() -> str:
    try:
        out = subprocess.run(  # nosec
            ["git", "-C", str(REPO_ROOT), "rev-parse", "--short=12", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        )
        return out.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return "unknown"


def build_manifest_dict() -> dict:
    surface_fps = compute_surfaces_state()
    content_hash = compute_content_hash(surface_fps)
    prev = load_previous_state()
    surfaces_changed = changed_surface_names(prev, surface_fps, content_hash)
    return {
        "schema": 1,
        "hash": content_hash,
        "generated": madrid_now_iso(),
        "version": read_version(),
        "surfaces": surfaces_changed,
        "_surface_fps": surface_fps,
        "_git_head": git_short_head(),
    }


def public_manifest(manifest: dict) -> dict:
    """Strip internal fingerprints from committed manifest."""
    return {
        "schema": manifest["schema"],
        "hash": manifest["hash"],
        "generated": manifest["generated"],
        "version": manifest["version"],
        "surfaces": manifest["surfaces"],
    }


def write_manifest(check_only: bool = False) -> int:
    full = build_manifest_dict()
    public = public_manifest(full)
    # After writing, the state is up to date: nothing changed relative to it.
    public["surfaces"] = []
    text = json.dumps(public, indent=2, sort_keys=True) + "\n"
    MANIFEST_PATH.parent.mkdir(parents=True, exist_ok=True)
    if check_only:
        if MANIFEST_PATH.is_file():
            if MANIFEST_PATH.read_text(encoding="utf-8") == text:
                return 0
            print("manifest: committed file differs from generated", file=sys.stderr)
            return 1
        print("manifest: missing template/manifest.json", file=sys.stderr)
        return 1
    MANIFEST_PATH.write_text(text, encoding="utf-8")
    STATE_PATH.write_text(
        json.dumps(
            {"hash": full["hash"], "surface_fps": full["_surface_fps"]},
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate template/manifest.json")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if committed manifest differs",
    )
    args = parser.parse_args()
    if args.check:
        full = build_manifest_dict()
        public = public_manifest(full)
        if not MANIFEST_PATH.is_file():
            print("manifest --check: missing file", file=sys.stderr)
            return 1
        try:
            on_disk = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("manifest --check: invalid json", file=sys.stderr)
            return 1
        for key in ("schema", "hash", "version", "surfaces"):
            if on_disk.get(key) != public.get(key):
                print("manifest --check: drift detected", file=sys.stderr)
                return 1
        return 0
    return write_manifest(check_only=False)


if __name__ == "__main__":
    sys.exit(main())