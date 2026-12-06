# ERP Transformation Canvas

A bilingual, visual and vendor-neutral discussion aid for planning ERP transformations.

**Approved implementation seed:** v0.11 (December 2026).  
**Repository:** https://github.com/crest-ip/erp-transformation-canvas  
**Target domain:** https://erptransformationcanvas.com

## First steps for a Codex agent

Read [docs/CODEX_BOOTSTRAP.md](docs/CODEX_BOOTSTRAP.md) and [AGENTS.md](AGENTS.md) **before modifying files**. The first objective is technical bootstrap, preview deployment and acceptance testing, not product redesign.

## Local build

```bash
python3 build.py
node --check src/canvas.js
```

Open `dist/index.html`. Everything is self-contained: no external libraries, services or backend are required. The source of truth is `src/` and `content/`; `dist/index.html` is generated.

For an HTTP preview run `python3 -m http.server 8765 --bind 127.0.0.1 --directory dist`
and open `http://127.0.0.1:8765/`. Exact-commit release packaging and the manual
preview/production gates are documented in [deployment operations](docs/DEPLOYMENT.md).

## Product shape

- Overview of twelve transformation areas using a light technical/isometric model board.
- Twelve area-specific drill-down diagrams, with clickable mini-map navigation and hover questions.
- Optional, session-local discussion marking rather than a mandatory diagnostic form.
- Swedish and English, light and dark modes, fullscreen, transition animations with reduced-motion fallback, A3 print styling.
- Business domains are represented with hexagons only under **02 Business Processes**.
- Methodological separation of information requirements, data realisation, integration requirements and technical implementation.

## Operating model

Technical implementation/deployment is delegated to Codex. Product content, diagrams and interaction decisions remain with Patrik Hallén and a separate content-development stream. Collaborating specialists can review content in later controlled releases.

Deployment of `erptransformationcanvas.com` requires a separately approved release. See [release policy](docs/RELEASE_POLICY.md) and [acceptance criteria](docs/RELEASE_ACCEPTANCE.md).

## Project documents

- [Bootstrap instructions](docs/CODEX_BOOTSTRAP.md)
- [Agent rules](AGENTS.md)
- [Release policy](docs/RELEASE_POLICY.md)
- [Release acceptance checklist](docs/RELEASE_ACCEPTANCE.md)
- [Design principles](docs/design-principles.md)
- [Content model](docs/content-model.md)
- [Decision log](docs/decision-log.md)

The content and diagrams are illustrative and do not claim customer-specific facts or individual partners' capabilities.
