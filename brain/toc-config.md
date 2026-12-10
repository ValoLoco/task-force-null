# TOC Config

Machine-readable toggles. Command reads this file before blockers, external sends, or idle goal generation. Dashboard and flag help: `./scripts/toc.sh`.

DELEGATE_BLOCKERS=false
DELEGATE_EXTERNAL=false
AUTONOMOUS_MODE=false

MIN_AARS_FOR_DELEGATION=5
MIN_COMPLETED_MISSIONS_FOR_DELEGATION=3

Delegation and autonomous mode apply only when the matching toggle is `true` and pushback is ready: at least `MIN_AARS_FOR_DELEGATION` real AAR entries in `brain/aar-log.md`, and at least `MIN_COMPLETED_MISSIONS_FOR_DELEGATION` completed missions (a `board.md` with at least one task, every status `done`; directories starting with `_` are templates). Load `brain/playbooks/autonomous-mode.md` when `AUTONOMOUS_MODE=true`.
