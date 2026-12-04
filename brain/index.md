# Brain Index

This file is a stub. Generate the path catalog on demand:

    python3 scripts/brain-index.py index --generate-index-md

or `tfn brain index --generate-index-md`. The catalog is written to `brain/index.generated.md` and is not committed.

**Read order for a new session:** `AGENTS.md`, then `brain/doctrine.md`, then the operator profile, then the active `missions/<slug>/mission.md`, `intel.md`, and `board.md`. Read `brain/toc-config.md` when toggles matter. Load a playbook under `brain/playbooks/` only when the task needs it.

**Write policy:** Operators append AARs; Lead proposes playbook drafts; Command promotes after Rule-of-Two (squad-native content only).
