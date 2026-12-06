# Preview and production operations

Prepared 2026-12-06. No upload, production release or DNS change has occurred.

## Release preparation

Keep `main` as the accepted baseline. Submit infrastructure changes through
`infra/preview-release` and a PR after the initial baseline push. No automatic
deployment workflow is installed. No credentials are stored in the repository.

```sh
python3 scripts/prepare_release.py canvas-v0.11-baseline
python3 -m http.server 8765 --bind 127.0.0.1 --directory dist
```

The packaging command uses a clean Git archive, validates JSON and 12 area IDs,
checks JavaScript syntax, rebuilds twice and rejects any mismatch against both
committed dist and the approved v0.11 hash. It produces a deterministic ZIP and
manifest under ignored `releases/`. Only `index.html` and preview `_headers`
are uploaded. Sources, documents, credentials and evidence stay out of hosting.
The manifest records the exact source SHA separately from the packaging script.
The script deliberately refuses later editorial versions until their baseline
acceptance is recorded in a reviewed change.

## Hosting proposal

Use a separate Cloudflare Pages Direct Upload project for review, proposed name
`erp-transformation-canvas-preview` (availability not verified). Existing Pages
use and signed-in access were verified in the Crest Chrome profile. The domain
zone is on that same account. Static asset requests do not incur request charges
under the documented Pages pricing; do not enable Functions or paid features.

Cloudflare now recommends Workers Static Assets for new sites. Pages remains a
practical preview proposal here because the account already uses it, ZIP upload
needs no new API credentials, and deployment can remain entirely manual.
Direct Upload projects cannot later switch to Git integration; create another
project if that becomes necessary. No hosting project has yet been created.

After public-preview approval, create the separate project through Workers &
Pages, upload the prepared ZIP, and record the actual provider URL and deployment
ID. The provider may suffix the project name. Do not invent the final URL.
Do not associate the canonical domain with this preview project.

Verify HTTPS, `/` and `/index.html`, downloaded HTML hash, headers, desktop/mobile
behavior and console before reporting a preview as ready. The preview is public
to anyone with its URL; `noindex` is not access control. If private review is
requested instead, configure and verify Access before uploading content.

Use the reviewed ZIP for each manual preview deployment; preserve ZIP, manifest,
SHA and provider deployment ID together. `Cache-Control: no-cache` requests
browser revalidation. Avoid additional zone caching rules; verify actual headers
and bytes after each release. An upload cannot be assumed successful from a click.

## Verified domain state and production plan

Cloudflare authoritative NS: `irma.ns.cloudflare.com`,
`yisroel.ns.cloudflare.com`. Zone DNS setup is Full, plan Free. The dashboard
shows six existing proxied A records, TTL Auto: apex, `www`, and wildcard each
point to `194.9.94.85` and `194.9.94.86`. These are current values, not proposed
Pages targets. HTTPS returned 200 with certificate verification enabled and
`x-powered-by: PHP/8.2.36`; the existing site is not this Canvas release.

Only after explicit approval of the release SHA and cutover:

1. Re-read/export DNS and relevant cache/redirect/Worker rules; preserve the
   existing origin and its service. Confirm the production project choice.
2. Deploy the approved artifact to a separate production project without a
   custom domain first. Verify bytes and behavior. Prepare production headers
   separately so preview indexing policy is not accidentally carried forward.
3. Use Pages > Custom domains > Set up a custom domain to associate
   `erptransformationcanvas.com`. Cloudflare creates the required CNAME for an
   apex on its nameservers. Resolve the two conflicting apex A records only as
   part of the approved cutover, using the exact target displayed by the provider.
   No nameserver change is needed. Leave wildcard and `www` unchanged until their
   intended behavior is approved. Never substitute Cloudflare edge IPs for origin
   or Pages targets.
4. Wait for custom-domain and certificate status to be Active; verify HTTPS,
   content hash, routing and redirects from outside the dashboard. Record time,
   SHA, deployment ID and pre/post DNS state.

## Rollback

For the first cutover, the prior site is the existing origin, not a prior Canvas
deployment. Restore the two apex A values above with proxied status and Auto TTL,
and remove the new conflicting Pages association/record as required. Re-read
actual saved pre-cutover values first; never rely on stale documentation. Verify
the former site over HTTPS. This DNS rollback is documented, not executed.

For later releases, retain the previous successful production deployment and ZIP.
Pages can roll back to retained successful production deployments, not preview
deployments. If a provider deployment is unavailable, redeploy its archived ZIP
and verify the recorded hash. Local recovery from the baseline Git tag and
deterministic package is tested; provider rollback awaits a real deployment.

## Provider references checked 2026-12-06

- [Direct Upload](https://developers.cloudflare.com/pages/get-started/direct-upload/)
- [Custom domains](https://developers.cloudflare.com/pages/configuration/custom-domains/)
- [Serving and caching](https://developers.cloudflare.com/pages/configuration/serving-pages/)
- [Rollback constraints](https://developers.cloudflare.com/pages/configuration/rollbacks/)
- [Static asset pricing](https://developers.cloudflare.com/pages/functions/pricing/)
