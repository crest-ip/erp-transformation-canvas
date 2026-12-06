# First release acceptance checklist — v0.11

Test the generated `dist/index.html` in a real browser. Distinguish **passed**, **failed**, **not tested**; provide screenshots and minimal reproducible bug descriptions. This checklist is not itself proof of execution.

## Build integrity

- [ ] `python3 build.py` succeeds with Python 3.
- [ ] `node --check src/canvas.js` succeeds.
- [ ] `content/*.json` parses and all 12 area keys exist in `content/pilots.json`.
- [ ] Fresh output is byte-identical to accepted baseline, or any differences are explicitly explained and approved.
- [ ] `dist/index.html` can run without external network access.

## Functional behavior

- [ ] Overview displays 12 numbered areas, including **01 – Program Governance**.
- [ ] All 12 areas open their own detail compositions, without missing labels or SVG overflow.
- [ ] Mini-map appears in detail view; current area is visibly marked.
- [ ] Each mini-map region has a readable full-number/full-name tooltip; clicking switches directly to another area.
- [ ] Mouse-over and keyboard focus make each work-area question discoverable.
- [ ] Optional discussion selection remains hidden by default, can be opened, changed and closed.
- [ ] Discussion selection does not demand completion and does not send data externally.
- [ ] Direct links among areas 03, 06 and 07 navigate correctly.
- [ ] Swedish/English switches all relevant user-facing content.
- [ ] Light/dark theme, fullscreen, and browser back/forward behavior are inspected; document current limitations rather than silently redesigning.
- [ ] Reduced-motion preference disables/simplifies transitions.
- [ ] A3 landscape print layout is legible.

## UX and operations

- [ ] Test at 1440×900 desktop and 390×844 mobile minimum.
- [ ] Check hover + keyboard on desktop, tap targets on touch viewports.
- [ ] No uncaught browser-console exceptions while navigating.
- [ ] All content is legible and no labels overlap in screenshots.
- [ ] Preview uses HTTPS and correct static asset routing.
- [ ] No secrets/cookies/analytics or personal data persistence added.
- [ ] Production DNS switch requires explicit approval.
- [ ] Rollback plan tested or mechanically verified.

## Review evidence template

```text
Candidate commit/tag:
Baseline artifact SHA-256:
Rebuilt artifact SHA-256:
Preview URL:
Hosting provider:
Desktop screenshot:
Mobile screenshot:
Passed / Failed / Not tested:
Known issues:
DNS/HTTPS status:
Rollback target:
Approval needed for:
```
