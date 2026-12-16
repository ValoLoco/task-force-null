#!/usr/bin/env python3
"""Ensure GRYPE_DB_VALIDATE_AGE=false never appears on release scans."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Any

try:
    import yaml
except ImportError:
    print("PyYAML required: pip install pyyaml", file=sys.stderr)
    sys.exit(1)

RELEASE_WORKFLOW = "release.yml"
SECURITY_WORKFLOW = "security-scan.yml"
FALSE_VALUES = frozenset({"false", "0", "no"})

PR_IF_PATTERN = re.compile(r"pull_request|github\.event_name\s*==\s*['\"]pull_request['\"]", re.I)


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _normalize_value(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip().strip('"').strip("'").casefold()


def _is_false_setting(value: Any) -> bool:
    return _normalize_value(value) in FALSE_VALUES


def _collect_env_hits(
    node: Any,
    *,
    inherited_if: str | None,
    location: str,
    hits: list[tuple[str, Any, str | None]],
) -> None:
    if not isinstance(node, dict):
        return

    local_if = node.get("if")
    effective_if = local_if if local_if is not None else inherited_if
    if isinstance(local_if, str):
        effective_if = local_if
    elif inherited_if is not None:
        effective_if = inherited_if

    env = node.get("env")
    if isinstance(env, dict) and "GRYPE_DB_VALIDATE_AGE" in env:
        hits.append((location, env["GRYPE_DB_VALIDATE_AGE"], effective_if if isinstance(effective_if, str) else None))

    jobs = node.get("jobs")
    if isinstance(jobs, dict):
        for job_id, job in jobs.items():
            if not isinstance(job, dict):
                continue
            job_if = job.get("if")
            job_effective = job_if if isinstance(job_if, str) else effective_if
            _collect_env_hits(job, inherited_if=job_effective, location=f"jobs.{job_id}", hits=hits)
            steps = job.get("steps")
            if isinstance(steps, list):
                for index, step in enumerate(steps):
                    if not isinstance(step, dict):
                        continue
                    step_name = step.get("name", f"step{index}")
                    step_if = step.get("if")
                    step_effective = step_if if isinstance(step_if, str) else job_effective
                    _collect_env_hits(
                        step,
                        inherited_if=step_effective,
                        location=f"jobs.{job_id}.steps[{index}] ({step_name})",
                        hits=hits,
                    )


def _load_workflow(name: str) -> dict[str, Any]:
    path = repo_root() / ".github" / "workflows" / name
    with open(path, encoding="utf-8") as handle:
        data = yaml.safe_load(handle)
    if not isinstance(data, dict):
        raise ValueError(f"{name}: workflow root must be a mapping")
    return data


def _release_has_db_update_before_scan(data: dict[str, Any]) -> bool:
    """Release scan must invoke run_split (includes grype db update)."""
    jobs = data.get("jobs")
    if not isinstance(jobs, dict):
        return False
    for job in jobs.values():
        if not isinstance(job, dict):
            continue
        steps = job.get("steps")
        if not isinstance(steps, list):
            continue
        for step in steps:
            if not isinstance(step, dict):
                continue
            run = step.get("run")
            if isinstance(run, str) and "run_split_template_armory_cve_scan.sh" in run:
                return True
    return False


def check_release_workflow() -> list[str]:
    errors: list[str] = []
    data = _load_workflow(RELEASE_WORKFLOW)
    hits: list[tuple[str, Any, str | None]] = []
    _collect_env_hits(data, inherited_if=None, location=RELEASE_WORKFLOW, hits=hits)

    for location, value, _if_expr in hits:
        if _is_false_setting(value):
            errors.append(
                f"{RELEASE_WORKFLOW} {location}: GRYPE_DB_VALIDATE_AGE must not be false on release scans"
            )
        elif _normalize_value(value):
            errors.append(
                f"{RELEASE_WORKFLOW} {location}: unexpected GRYPE_DB_VALIDATE_AGE={value!r} (release must use default validation)"
            )

    if not _release_has_db_update_before_scan(data):
        errors.append(
            f"{RELEASE_WORKFLOW}: release CVE scan must call run_split_template_armory_cve_scan.sh (includes grype db update)"
        )

    return errors


def check_security_scan_workflow() -> list[str]:
    errors: list[str] = []
    data = _load_workflow(SECURITY_WORKFLOW)
    hits: list[tuple[str, Any, str | None]] = []
    _collect_env_hits(data, inherited_if=None, location=SECURITY_WORKFLOW, hits=hits)

    for location, value, if_expr in hits:
        if not _is_false_setting(value):
            continue
        if not if_expr or not PR_IF_PATTERN.search(if_expr):
            errors.append(
                f"{SECURITY_WORKFLOW} {location}: GRYPE_DB_VALIDATE_AGE=false requires a pull_request-only if condition"
            )

    return errors


def main() -> int:
    errors = check_release_workflow() + check_security_scan_workflow()
    if errors:
        for msg in errors:
            print(f"FAIL {msg}", file=sys.stderr)
        return 1

    print(f"OK   {RELEASE_WORKFLOW}: no GRYPE_DB_VALIDATE_AGE=false; release scan uses run_split (db update)")
    print(f"OK   {SECURITY_WORKFLOW}: GRYPE_DB_VALIDATE_AGE=false absent (PR db update path uses default validation)")
    print("check_grype_db_validate_age_policy: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())