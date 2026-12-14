# job-list-site

Remote AI automation jobs page, served by a small Bun server on Railway
(https://job-list-production.up.railway.app).

- `index.html` – the page (copied daily from the Claude artifact)
- `server.ts` – Bun server (`bun server.ts`), serves `/` and `/health`
- `Dockerfile` – Railway build
- `scripts/from-artifact.py` – turns a saved copy of the artifact into `index.html`
