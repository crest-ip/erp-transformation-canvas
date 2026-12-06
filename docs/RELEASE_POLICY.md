# Release policy

## Branches and environments

| Ref/environment | Purpose | Publication rule |
|---|---|---|
| `main` | Approved product source baseline and accepted changes | Never deploy to production automatically without explicit go-ahead |
| `feature/*`, `content/*`, `infra/*` | Proposed changes | PR + preview; do not mutate production |
| `preview` / provider preview URL | Technical and content acceptance | May be shared privately for review |
| `erptransformationcanvas.com` | Public stable site | Exact approved SHA only, explicit owner approval |

## Versions

- Keep iterative build versions (0.11, 0.12, etc.) distinct from externally published releases.
- Tag the accepted initial seed `canvas-v0.11-baseline` if available; avoid overwriting existing tags.
- Use Git commit SHA as the authoritative deployment identity, plus a short human-readable release label.
- Any content change increments the internal iteration and must be listed in release notes.
- Archive or retain the prior release artifact and commit for rollback.

## Content delivery contract

Each delivery from the content stream must include updated files, concise change log, stable area IDs, information on changed diagrams/questions/translations, and any new source references. Codex reviews technical compatibility only; no editorial reinterpretation. Validate both Swedish and English.

## Release gates

1. **Build:** clean source build, validated JSON, no syntax errors, output available.
2. **Behavior:** all twelve areas, mini-map, tooltips, hover and focus, optional assessment, related links and toggles tested.
3. **Visual:** desktop/mobile screenshots compared to v0.11; no incidental changes.
4. **Operations:** preview works over HTTPS; DNS and SSL requirements checked; release SHA recorded.
5. **Decision:** explicit Patrik approval to publish exact artifact.
6. **Post-release:** validate domain, redirects and rollback path; record release date, commit, issues.
