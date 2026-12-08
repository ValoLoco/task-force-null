# AAR Log

Format per entry (also used by `scripts/aar.sh`):

```
## YYYY-MM-DDTHH:MM:SSZ | mission:<slug>
- Outcome:
- Friction:
- Fix:
```

---

## 2026-11-28T07:53:31Z | mission:setup-mission
- Outcome: setup-mission closed: T-1 through T-5 done with evidence; start.sh already resolved the slug as active; Command recorded next goals under the owner's 2026-11-28 autonomous go-ahead.
- Friction: verify.sh / test_setup.sh false-fails when local Inkling weights already exist; detect-models inventory lists 32000 context tokens while live llama-server runs --ctx-size 2048 (intel R-2); T-5 had no owner-stated objective and needed an autonomous go-ahead to close.
- Fix: Record next slugs example-mission (close leftover T-2 template AAR) then repo-health (fix the test_setup.sh false failure and probe live n_ctx into models.md) without deploying or activating them and without enabling AUTONOMOUS_MODE; treat 2048 as live capacity until inventory is corrected.

## 2026-11-28T11:49:02Z | mission:buenatura-advisory
- Outcome: ADV-T5 PR 8 FAIL. A1-A3 and bun build/tsc pass at head 95253ea. A4 fails: banned funding labels remain in offer-data.ts and still render on the Partner Seat.
- Friction: gh had no credentials, so the branch was materialized via cursor-github get_file_contents instead of git clone. No preview URL.
- Fix: Builder should remove fundingLabel and netLabel (EN/PT/ES) and drop Partner Seat fundingRate/netAfterFunding, or stop rendering those labels, so the banned phrases do not appear anywhere in src or dist.

## 2026-12-01T17:21:56Z | mission:unknown
- Outcome: Models auto-detected on tfn doctor run; bindings written to squad.env
- Friction: Models not auto-detected when running tfn doctor -- health check reports 0
- Fix: Enhanced tfn doctor to auto-run scripts/detect-models.sh; tfn sync also refreshes inventory

## 2026-12-02T11:29:11Z | mission:unknown
- Outcome: All 8 security verification tasks completed; no secrets found in git history; .gitignore updated; security.md documented; push/pull round-trip verified
- Friction: No brain sync CLI script exists as standalone; brain sync logic lives in tfn.py
- Fix: Verified directly via git push/pull cycle against /tmp/tfn-brain-test remote

## 2026-12-08T21:12:38Z | mission:operator-badge-sync
- Outcome: Operator badges synced to README and Mission Control website; recon badge made transparent; core PR #24 and website PR #1 closed as superseded; PRs #21/#22 left open for separate rebase/review.
- Friction: No dedicated mission slug or board card existed for this task, so Command executed the integration directly instead of dispatching Lead/Builder/Medic-QA/Comms; the first em-dash sweep missed prose headings and needed a second pass; PRs #21/#22 are stacked on an older base and would regress current scripts if merged wholesale.
- Fix: Committed badge/README/website changes and this AAR to main; verified recon badge RGBA transparency (corner alpha 0, center alpha 255), no new tsc errors in touched website files, and em-dash scan clean on edited prose; #21/#22 need a separate rebase/review before any merge.
