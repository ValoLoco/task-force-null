# Mission Board: api-integration-mvp

## Task Template

| ID | Title | Owner | Status | Acceptance |
|----|-------|-------|--------|------------|
| T-1 | Recon: API spec, auth flows, rate limits | recon | todo | intel.md updated with endpoints, auth, limits |
| T-2 | Build: Client module with OAuth2, rate limiter, retries | builder | todo | Module passes unit tests |
| T-3 | Build: Error hierarchy and retry policies | builder | todo | All error types covered |
| T-4 | QA: Integration test against test endpoint | medic-qa | todo | verify.sh passes |
| T-5 | Deploy: Publish to internal registry | lead | todo | Package installs cleanly |

## Gates

| Gate | Criteria | Verifier |
|------|----------|----------|
| recon-complete | intel.md complete with endpoint docs, auth flows, rate limits | lead |
| build-done | Client module works, unit tests pass, mypy clean | medic-qa |
| qa-pass | verify.sh passes, integration test against mock API | medic-qa |
| deploy-ready | Package published, `tfn mission add` installs | command |

## Squad Environment
Copy `squad.env.tmpl` to `squad.env` and fill in model bindings.
