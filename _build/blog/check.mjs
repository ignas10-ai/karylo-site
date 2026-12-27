// Straipsnio patikra (2026-12-27). Naudoja publish.mjs, pildymas.yml ir straipsnių rašytojas.
// CLI: node _build/blog/check.mjs [failas.json ...]  (be argumentų – visa eilė). Išeina su 1, jei yra klaidų.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const SITE = path.resolve(HERE, '../..');
const QUEUE = path.join(HERE, 'eile');
const DONE = path.join(QUEUE, 'paskelbta');
export const CATS = ['Kainos', 'Google matomumas', 'Planavimas', 'Funkcijos', 'Platformos'];
const PALS = ['peach', 'rose', 'sand', 'sage', 'mist', 'lilac'];
const TAGS = ['p', 'h2', 'h3', 'ul', 'ol', 'li', 'strong', 'em', 'a'];
const text = (h) => h.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
const jsons = (d) => (fs.existsSync(d) ? fs.readdirSync(d).filter((f) => f.endsWith('.json')).map((f) => path.join(d, f)) : []);
const shingles = (s) => { const w = text(s).toLowerCase().match(/[\p{L}\d]+/gu) || []; const r = new Set(); for (let i = 0; i + 6 <= w.length; i++) r.add(w.slice(i, i + 6).join(' ')); return r; };

export function check(q, file = '') {
  const e = [];
  const str = (k, a, b) => { if (typeof q[k] !== 'string' || !q[k].trim()) e.push(`trūksta ${k}`); else if (q[k].length < a || q[k].length > b) e.push(`${k}: ${q[k].length} ženklų, reikia ${a}–${b}`); };
  if (!q || typeof q !== 'object') return ['ne JSON objektas'];
  str('slug', 5, 70); str('date', 10, 10); str('cat', 3, 40); str('seo_title', 25, 65); str('title', 20, 120); str('desc', 110, 165); str('card', 60, 170); str('body', 2500, 14000);
  if (e.length) return e;
  if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(q.slug)) e.push('blogas slug');
  if (!/^\d{4}-\d\d-\d\d$/.test(q.date) || Number.isNaN(Date.parse(q.date))) e.push('bloga data');
  if (!CATS.includes(q.cat)) e.push(`bloga kategorija: ${q.cat}`);
  if (!Array.isArray(q.tldr) || q.tldr.length < 3 || q.tldr.length > 5 || q.tldr.some((t) => typeof t !== 'string' || /[<>]/.test(t))) e.push('tldr: 3–5 eilutės be HTML');
  if (!Array.isArray(q.related) || q.related.length < 2 || q.related.length > 4) e.push('related: 2–4 straipsniai');
  const c = q.cover || {};
  if (!PALS.includes(c.pal)) e.push('cover.pal');
  if (!Array.isArray(c.items) || c.items.length < 4 || c.items.length > 5 || c.items.some((i) => typeof i !== 'string' || i.length > 32)) e.push('cover.items: 4–5 po iki 32 ženklų');
  for (const [k, n] of [['eyebrow', 30], ['ttl', 30], ['tag', 42]]) if (typeof c[k] !== 'string' || !c[k] || c[k].length > n) e.push(`cover.${k}: iki ${n} ženklų`);

  // HTML
  const words = text(q.body).split(' ').length;
  if (words < 480) e.push(`per trumpas: ${words} žodžių, reikia bent 480`);
  if ((q.body.match(/<h2>/g) || []).length < 3) e.push('reikia bent 3 <h2>');
  for (const [, t] of q.body.matchAll(/<\/?([a-zA-Z0-9]+)/g)) if (!TAGS.includes(t)) { e.push(`neleistina žyma <${t}>`); break; }
  for (const m of q.body.matchAll(/<([a-z0-9]+)\s+([^>]*)>/g)) if (m[1] !== 'a' || !/^href="[^"]+"$/.test(m[2])) { e.push(`neleistini atributai: ${m[0].slice(0, 60)}`); break; }
  for (const t of TAGS) if ((q.body.match(new RegExp(`<${t}[ >]`, 'g')) || []).length !== q.body.split(`</${t}>`).length - 1) e.push(`neuždaryta <${t}>`);

  // nuorodos: tik į esamus savo puslapius
  const links = [...q.body.matchAll(/href="([^"]*)"/g)].map((m) => m[1]);
  if (links.length < 2) e.push('reikia bent 2 vidinių nuorodų');
  for (const l of links) if (!/^\/[a-z0-9/-]+$/.test(l) || !fs.existsSync(path.join(SITE, `${l}.html`))) e.push(`neveikianti ar išorinė nuoroda: ${l}`);
  for (const r of Array.isArray(q.related) ? q.related : []) if (!fs.existsSync(path.join(SITE, 'blogas', `${r}.html`))) e.push(`related neegzistuoja: ${r}`);

  // tekstas
  const all = [q.title, q.seo_title, q.desc, q.card, ...(q.tldr || []), text(q.body), JSON.stringify(c)].join(' ');
  if (/—/.test(all)) e.push('ilgas brūkšnys (—)');
  if (/[“”][^“”„]{1,80}”|(^|\s)"\p{L}/u.test(text(q.body))) e.push('ne lietuviškos kabutės, reikia „…“');
  const bad = all.match(/garantuo(ju|jame) (pirmą|1)|Karylo AI|built\.lt|sinteka|noveo|refront|sitex|kaip dirbtinis intelektas|kaip AI modelis|\bTODO\b|lorem ipsum|undefined|\[object/i);
  if (bad) e.push(`draudžiamas tekstas: ${bad[0]}`);
  if (/[\w.+-]+@[\w-]+\.[a-z]{2,}|\+370|\b8 ?6\d\d ?\d{5}\b/.test(all)) e.push('straipsnyje neturi būti el. pašto ar telefono');
  if (/[а-яё]/i.test(all)) e.push('kirilica tekste');
  if ((text(q.body).match(/[ąčęėįšųūž]/gi) || []).length < words * 0.2) e.push('trūksta lietuviškų raidžių');

  // dublikatai
  if (fs.existsSync(path.join(SITE, 'blogas', `${q.slug}.html`))) e.push('toks straipsnis jau paskelbtas');
  const mine = shingles(q.body);
  for (const f of [...jsons(QUEUE), ...jsons(DONE)]) {
    if (file && path.resolve(f) === path.resolve(file)) continue;
    let o; try { o = JSON.parse(fs.readFileSync(f, 'utf8')); } catch { continue; }
    if (o.slug === q.slug) e.push(`toks slug jau yra: ${path.basename(f)}`);
    if (typeof o.body !== 'string') continue;
    let same = 0; for (const s of shingles(o.body)) if (mine.has(s)) same++;
    if (same / Math.max(1, mine.size) > 0.08) e.push(`per panašus į ${o.slug} (${Math.round((same / mine.size) * 100)} %)`);
  }
  return e;
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const files = process.argv.slice(2).length ? process.argv.slice(2) : jsons(QUEUE);
  let bad = 0;
  for (const f of files) {
    let e; try { e = check(JSON.parse(fs.readFileSync(f, 'utf8')), f); } catch (x) { e = [`blogas JSON: ${x.message}`]; }
    if (e.length) bad++;
    console.log(`${e.length ? 'KLAIDA' : 'OK'} ${path.basename(f)}${e.map((x) => `\n   - ${x}`).join('')}`);
  }
  console.log(`Patikrinta ${files.length}, su klaidomis ${bad}`);
  process.exit(bad ? 1 : 0);
}
