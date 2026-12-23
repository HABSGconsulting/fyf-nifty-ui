# Email the yield table, update the Debt funds page

1. In Cloudflare: Email, Email Routing, enable it for your domain, add a custom address such as `yields@yourdomain`.
2. In this folder: `npm install`, edit `ALLOWED_SENDER` in `wrangler.toml`, then `npx wrangler deploy`.
3. Set the three secrets (paste each into the prompt Wrangler shows; do not send them to anyone):
   `npx wrangler secret put GEMINI_API_KEY` (a free-tier key), `GITHUB_TOKEN` (fine-grained, only this repo, Contents read and write), `SUBJECT_TOKEN` (any word).
4. In Email Routing, set the custom address's action to "Send to a Worker" and pick `fyf-debt-email`.
5. Each day: email the image from your own address to that address, with your subject word anywhere in the subject.

What happens: the Worker reads the image with Gemini and writes only the numbers to `data/debt/inbox/<date>.json`. The image is not stored. The workflow
`debt-yields.yml` checks them (`scripts/debt_yields_ingest.py`: date, ranges, no wild jumps, every label known) and updates `data/debt/yields.json`. The numbers are for private use; no public page shows them.
If a check fails nothing changes and an issue is opened. If the table changes a row label, add it to `config/debt_aliases.json`.
To enter numbers by hand, put a file of the same shape in `data/debt/inbox/`.
