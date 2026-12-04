# Doctrine

## Standing Rules

1. YAGNI and Carbon Fiber: smallest working solution, stdlib and POSIX only in this template tooling.
2. Profiles and `AGENTS.md` are domain-agnostic; mission context lives only under `missions/<slug>/`.
3. One owner per active task on `board.md`.
4. Max handoff hops: two (see `brain/playbooks/handoff-protocol.md`).
5. Never use em dashes in repo prose, docs, or comments.

Persona, chain of command, and session start live in `AGENTS.md`. Load a playbook under `brain/playbooks/` only when the current task needs it. Toggles live in `brain/toc-config.md`.

## Human Approval Gates (Hard Stop)

External publish and destructive actions stop for the human unless `DELEGATE_EXTERNAL=true` in `brain/toc-config.md` and pushback is ready (thresholds in that file):

- External publish (web, email, social, customer channel).
- Destructive data or infra actions.

These always stop for the human:

- Credential creation, rotation, or storage outside approved secret stores.
- Doctrine or mission limit exceptions.

## Rule-of-Two Promotion

A practice moves from AAR to `brain/playbooks/<name>.md` only after **two** independent AAR entries cite the same **Fix** for the same **Friction** class. Command records promotion in `brain/aar-log.md` with timestamp and playbook path.
