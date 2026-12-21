# Grype JSON fixtures

## `grype-report-minimal.json`

Generated from real Grype output, trimmed to five `matches` entries while keeping top-level
blocks (`source`, `distro`, `descriptor`, and related fields).

Command (run 2026-12-10):

```bash
grype alpine:3.18 -o json > /tmp/grype-alpine-full.json
```

- Grype version: **0.122.1** (`grype version`)
- Image: **alpine:3.18** (Grype resolved to alpine 3.18.12 at scan time)

After generation, the `matches` array was reduced to the first five entries for a smaller test fixture.