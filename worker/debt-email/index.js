// Email Worker: you email the daily yield-table image to an address on your own domain; this reads it and
// sends ONLY the numbers to the repo (data/debt/inbox/<date>.json). The image itself is never stored.
// The GitHub Action (.github/workflows/debt-yields.yml) then checks the numbers and updates data/debt/yields.json. Private use only; no web page shows them.
//
// Secrets and variables (set in Cloudflare, never in chat or in the repo):
//   GEMINI_API_KEY   a free-tier key         (secret)
//   GITHUB_TOKEN     fine-grained token, this repo only, Contents: read and write   (secret)
//   ALLOWED_SENDER   your own email address  (variable)  - mail from anyone else is dropped
//   SUBJECT_TOKEN    a word you put in the subject, e.g. "yields-xyz"   (secret) - a second lock
//   REPO             e.g. HABSGconsulting/fyf-nifty-ui   (variable);  BRANCH optional, default main;  MODEL optional
import PostalMime from "postal-mime";

const PROMPT = `This image is a table of indicative yields and durations of debt mutual fund categories, with a date printed on it.
Return ONE JSON object and nothing else:
{"as_of":"YYYY-MM-DD",
 "rows":[{"label":"<row label exactly as printed>","ytm":<yield to maturity in %>,"md":<modified duration in years>}],
 "target_maturity":[{"kind":"<index type as printed>","maturity":"<Mon YYYY>","ytm":<number>,"md":<number>}]}
Rules: copy numbers exactly as printed; do not include scheme names or assets; the date is the date printed on the table (day/month/year, Indian order);
if a column is missing for a row leave that row out; if you cannot read the table reply {"as_of":null}.`;

export function parseReply(text) {
  const m = String(text || "").match(/\{[\s\S]*\}/);
  if (!m) throw new Error("no JSON in reply");
  const j = JSON.parse(m[0]);
  if (!j.as_of || !/^\d{4}-\d{2}-\d{2}$/.test(j.as_of)) throw new Error("date not read");
  if (!Array.isArray(j.rows) || j.rows.length < 10) throw new Error("too few rows");
  return { as_of: j.as_of, rows: j.rows, target_maturity: Array.isArray(j.target_maturity) ? j.target_maturity : [] };
}

function b64(u8) { let s = ""; for (let i = 0; i < u8.length; i += 0x8000) s += String.fromCharCode.apply(null, u8.subarray(i, i + 0x8000)); return btoa(s); }

async function read(env, mime, data) {
  const r = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/${env.MODEL || "gemini-3.5-flash-lite"}:generateContent`, {
    method: "POST", headers: { "x-goog-api-key": env.GEMINI_API_KEY, "Content-Type": "application/json" },
    body: JSON.stringify({ contents: [{ parts: [{ text: PROMPT }, { inline_data: { mime_type: mime, data: b64(data) } }] }], generationConfig: { temperature: 0 } }),
  });
  if (!r.ok) throw new Error("Gemini HTTP " + r.status);
  const j = await r.json();
  return parseReply(((j.candidates || [])[0]?.content?.parts || []).map(p => p.text || "").join(""));
}

async function commit(env, name, obj) {
  const path = `data/debt/inbox/${name}.json`, url = `https://api.github.com/repos/${env.REPO}/contents/${path}`;
  const h = { Authorization: "Bearer " + env.GITHUB_TOKEN, "User-Agent": "fyf-debt-email", Accept: "application/vnd.github+json" };
  const branch = env.BRANCH || "main";
  let sha; const ex = await fetch(`${url}?ref=${branch}`, { headers: h }); if (ex.ok) sha = (await ex.json()).sha;
  const body = { message: `Debt yields: raw extraction for ${obj.as_of}`, branch, content: btoa(JSON.stringify(obj, null, 1)), ...(sha ? { sha } : {}) };
  const r = await fetch(url, { method: "PUT", headers: h, body: JSON.stringify(body) });
  if (!r.ok) throw new Error("GitHub HTTP " + r.status);
}

export default {
  async email(message, env) {
    if ((message.from || "").toLowerCase() !== String(env.ALLOWED_SENDER || "").toLowerCase()) return;     // silently drop
    const mail = await PostalMime.parse(message.raw);
    if (!env.SUBJECT_TOKEN || !(mail.subject || "").includes(env.SUBJECT_TOKEN)) return;
    const img = (mail.attachments || []).find(a => /^image\/(png|jpeg|webp)$/.test(a.mimeType));
    if (!img) { message.setReject("No PNG or JPEG attachment found"); return; }
    try {
      const out = await read(env, img.mimeType, new Uint8Array(img.content));
      await commit(env, out.as_of, out);
    } catch (e) { message.setReject("Could not read the table: " + e.message); }
  },
};
