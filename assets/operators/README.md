# Operator avatars

Convention: one transparent PNG per operator at `assets/operators/<slug>.png`.

| Slug | Operator | Rank / role symbols (intended artwork) |
|------|----------|------------------------------------------|
| `command` | Command | Star and three chevrons |
| `lead` | Lead | Arrow and two chevrons |
| `recon` | Recon | Crosshair and eye |
| `builder` | Builder | Hammer and wrench |
| `medic-qa` | Medic QA | Medical cross and check mark |
| `comms` | Comms | Signal waves and keyhole |

These paths are listed in `template/template.json` (`avatars`), fingerprinted in the `avatars` manifest surface, and arrive in any checkout created or updated by `./scripts/provision-taskforce.sh` or `tfn provision`.

TOC dashboards do not load these images yet.
