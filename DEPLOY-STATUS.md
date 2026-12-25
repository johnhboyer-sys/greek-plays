# Deploy status

What is live at `greekdrama.johnhboyer.com`, and from what. One line per
deploy, newest first. `docs/cloudflare.md` says how to deploy.

## Live

Since 2026-12-25: built from `6dec918` (PR #22's merge) by CI's site run
51451192687, Worker version `56c37337-c8d3-4258-82e9-31c79369cffa`. The
version before it, for a rollback, is `867c0f2f-508f-4905-9096-2d61a3a9c50d`.

## Deploys

| Date | Commit | How | Tag | Notes |
|---|---|---|---|---|
| 2026-12-25 | `6dec918` | CI's bundle, then `npm run deploy:cloudflare -- --deploy` | `deploy/2026-12-25` | PRs #16 to #22: the December fixes to the English translations, fonts served from the site, new page titles and author record, the About page. 782 files uploaded; 0 broken links; 252 live pages, every font, and 80 data files the same as the build |
| 2026-11-23 | `35d4981` | `build:public` and `wrangler deploy` by hand | none (no tag step then) | PRs #14 and #15: lemma accents, the lexicon's sort switch. Read from the site; the Worker's version id is recorded in a session's notes only, not confirmed here |
| 2026-11-19 | `bf4c79c` | by hand | none | The deploy the 2026-11-20 snapshot holds (its data names `bf4c79c-2026-11-19`) |
| 2026-10-24 | | by hand | none | Launch on the custom domain (`app/wrangler.jsonc`) |

Earlier deploys are not recorded here.

## The deploy script

`npm run deploy:cloudflare` (`scripts/deploy-cloudflare.mjs`, phase 3) ran
its first real deploy on 2026-12-25, with the first `deploy/<date>` tag. It
took CI's bundle, not a local build: unpack `greek-plays-bundle` into
`app/dist`, check and move out `SHA256SUMS`, and copy in
`app/public/feedback-endpoint.json`. `uv sync` in `pipeline/` rewrites
`uv.lock`; restore it before the deploy, or the tag is skipped.
