# Codex Bootstrap — ERP Transformation Canvas

**Status:** implementation handoff; first publication NOT authorized by this document.  
**Repository:** https://github.com/crest-ip/erp-transformation-canvas  
**Domain:** https://erptransformationcanvas.com (owned; hosting/DNS/provider and readiness not yet verified)  
**Accepted product baseline:** v0.11, self-contained static HTML build  
**Product owner / final approval:** Patrik Hallén  
**Implementation owner:** Codex deployment agent  
**Content owner:** Patrik and the separate ChatGPT content-development workstream.

## 1. Mission

Establish a safe, repeatable release pipeline for the already-designed ERP Transformation Canvas. The first release is a working *shared discussion framework*, not a complete consultancy offering or a production readiness assessment. Colleagues in Finance Tech / finance processes and technical integration, data migration and security should be able to explore the same 12-area model and understand how their expertise connects with a broader ERP transformation.

### Deliverables of the first implementation phase

1. A version-controlled baseline faithfully reproducing v0.11.
2. Clear source/build/deploy separation and a reproducible build.
3. An isolated preview/staging URL, HTTPS, and smoke-test results.
4. A documented, reversible production deployment approach for `erptransformationcanvas.com` with DNS instructions based on **verified provider specifics**.
5. A release candidate report with exact Git commit, public/private visibility, screenshots, test matrix, known issues and rollback procedure.
6. **Only after explicit approval:** publish that exact verified commit to the production domain.

## 2. Verified starting conditions

At bootstrap preparation, GitHub metadata showed `crest-ip/erp-transformation-canvas` as a **public, empty repository**, default branch `main`. The connected GitHub integration was read-only for this repository. Therefore the agent must check *current* repository contents, auth and permissions; do not assume any files are already committed or that this handoff is already pushed.

The delivery archive contains a complete v0.11 project at `erp-transformation-canvas/`. It is the seed. `dist/index.html` is also available as the self-contained release artifact. Do not fetch an old repository version as a substitute.

### Layout

```text
erp-transformation-canvas/
  AGENTS.md
  README.md
  build.py
  content/*.json
  src/index.html
  src/styles.css
  src/canvas.js
  dist/index.html
  docs/CODEX_BOOTSTRAP.md
  docs/RELEASE_ACCEPTANCE.md
  docs/RELEASE_POLICY.md
  docs/decision-log.md
  docs/content-model.md
  docs/design-principles.md
  docs/interaction-design.md
```

`python3 build.py` embeds CSS, JS and every `content/*.json` data file into `dist/index.html`. The site presently needs **no backend or network calls**, so static hosting is suitable. The generated `dist/index.html` is the release artifact, while `src/` and `content/` remain canonical sources.

## 3. First working session — exact order

### A. Inspect, don't rebuild the product

- Check repository URL, default branch, existing files, current permissions and any protection rules. If empty, initialize with seed files from this archive.
- Verify original source tree and locally build: `python3 build.py`.
- Run `node --check src/canvas.js`, JSON validation and browser smoke tests.
- Record SHA-256 of the baseline `dist/index.html`; a deployment-only change must not alter product visuals or behavior.
- Do not silently rewrite the application to a new framework or refactor diagrams.

### B. Establish controlled versioning

- Populate `main` with the baseline **only if the repository remains empty**. Otherwise reconcile without overwriting existing work.
- Tag the exact accepted code baseline, e.g. `canvas-v0.11-baseline`; confirm the tag does not conflict.
- Set up a minimal `README` that explains local build and preview. Preserve the existing substantive project documents.
- Establish `main` as production candidate source; use short-lived branches/PRs for deployment changes and future content releases.

### C. Implement deployment in preview first

- Select a static host after examining actual available access, cost, DNS ownership and existing infrastructure. Suitable candidates include GitHub Pages, Cloudflare Pages or Netlify; **none has been chosen by the product owner**.
- Prefer host-managed HTTPS certificates, zero secrets in source and no external runtime dependencies.
- Create a preview URL separate from the canonical domain.
- Ensure project-root / root path requests resolve to `index.html`; handle cache invalidation for future releases.
- Prepare GitHub Actions only where needed and supported by permissions; prevent automatic publication to the production domain until explicit approval.
- Document provider-specific DNS records *after* verifying the provider's instructions; do not invent A, AAAA or CNAME targets.

### D. Produce a release candidate report

Report:
- repository and exact commit SHA/tag,
- candidate preview URL and hosting provider,
- `erptransformationcanvas.com` DNS/HTTPS state (verified vs pending),
- checklist evidence and screenshots at desktop + mobile widths,
- any deviations from v0.11 and remediation,
- deployment and rollback steps,
- precise actions requiring Patrik's decision or access.

**Stop before production cutover.** Do not interpret 'bootstrap' as authorization to expose the live domain.

## 4. Accepted product behavior — do not reimagine

- Level 1: a restrained, predominantly white/gray-blue technical design board with 12 clickable work areas, numbered 01–12. Deep navy appears mainly in type; red only for accents, selection and interaction. No buildings, stick figures, animated decorative lines or flat dashboard cards.
- Level 2: twelve content-specific illustrations, not twelve identical grids; the business hexagons belong to area 02 only.
- Navigation: area transition into detail; clickable mini-map shows current position, hover/focus highlights and **full-name tooltips**, direct switching without returning to overview.
- Discussion: area-specific questions appear on mouse-over/focus. Voluntary discussion selections (scope, competence, capacity, method/tools) are hidden unless requested and are session-only. They are **not assessments of customers**.
- Cross-area links among 03 Requirements & Fit-to-Standard, 06 Information & Data Migration and 07 Systems & Integrations.
- English/Swedish toggle, dark mode, fullscreen, reduced motion and A3 landscape print remain supported.
- Area 03 centers on solution dialogue and standardization; areas 06 and 07 distinguish information requirements from technical data and integration realisation. Avoid requiring a canonical data model or API-led integration as a mandatory design.

## 5. Boundaries between implementation and editorial work

**Allowed without product redesign approval**: hosting configuration; build reproducibility; CI testing; security headers suited to current inline CSS/JS; DNS/SSL; operational documentation; navigation bug fixes that exactly restore approved behavior, with evidence.

**Require prior agreement**: copy, diagrams, detailed topic structure, method claims, icons, new navigation concepts, lead capture, external analytics, privacy features, partner logos, pricing, roles/capability claims or moving to a frontend framework.

## 6. Working model for subsequent releases

Content owner delivers a versioned change package and release notes. Codex imports into a branch, validates JSON, rebuilds from source, runs automated/manual test checklist, creates a preview and proposes a release PR. Patrik approves both editorial changes and the specific production cutover. Record deployed SHA and release date. Keep the prior production artifact for immediate rollback.

The live website should remain stable while editorial versions are in progress. Do not publish every prototype or merge on faith.

## 7. First task statement

> Bootstrap `crest-ip/erp-transformation-canvas` from the attached approved v0.11 seed. Preserve the product exactly, establish a reproducible static build, prepare a preview-based hosting/deployment pipeline for `erptransformationcanvas.com`, execute the acceptance checklist and report preview URL, exact commit and production DNS/SSL plan. Do not publish to the production domain or change product content/visual identity without explicit approval.
