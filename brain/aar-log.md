# AAR Log

Format per entry (also used by `scripts/aar.sh`):

```
## YYYY-MM-DDTHH:MM:SSZ | mission:<slug>
- Outcome:
- Friction:
- Fix:
```

---

## 2026-12-01T17:21:56Z | mission:unknown
- Outcome: Models auto-detected on tfn doctor run; bindings written to squad.env
- Friction: Models not auto-detected when running tfn doctor -- health check reports 0
- Fix: Enhanced tfn doctor to auto-run scripts/detect-models.sh; tfn sync also refreshes inventory
