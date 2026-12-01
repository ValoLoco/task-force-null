---
name: tfn-skill-genome-prompt
description: Manage TFN Skill Genome - auto-promotion engine
version: 1.0.0
---

# TFN Skill Genome Prompt

Manage the Skill Genome auto-promotion engine: scan AARs, promote Rule-of-Two candidates, export as Pi package.

## Commands

```bash
# Scan AARs for recurring patterns
/tfn skill-genome scan

# Show genome status
/tfn skill-genome status

# Promote Rule-of-Two candidates
/tfn skill-genome promote
/tfn skill-genome promote --all

# Export as Pi package for other TFN instances
/tfn skill-genome export --output ./dist
```

## How It Works

1. **Scan** reads `brain/aar-log.md` for friction-fix patterns
2. **Group** by friction class (Rate Limiting, False Positives, etc.)
3. **Count** occurrences across missions
4. **Trigger** when same fix for same friction class ≥2 times (Rule-of-Two)
5. **Generate** playbook draft under `brain/playbooks/`
6. **Promote** after Command review → Active playbook
7. **Export** as `@buenatura/tfn-skill-genome` Pi package

## Rule-of-Two

> A practice moves from AAR to `brain/playbooks/` only after **two** independent AAR entries cite the same **Fix** for the same **Friction** class.

## Confidence Scoring

| Occurrences | Confidence |
|-------------|------------|
| 2 | 50% |
| 3 | 60% |
| 4 | 70% |
| 5+ | 80-90% |

## Output

- `brain/skill-genome.json` - Persistent pattern database
- `brain/playbooks/<slug>.md` - Promoted playbooks
- `tfn-skill-genome.tgz` - Portable Pi package

## Integration

Run in CI: `./scripts/skill-genome.py scan && ./scripts/skill-genome.py promote --all`