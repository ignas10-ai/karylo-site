// Kasdienis blogo publikavimas (2026-12-06). Paima VIENĄ seniausią eilės straipsnį, kurio data <= šiandien,
// iš eile/*.json, sukuria blogas/<slug>.html pagal gyvo straipsnio šabloną, viršelį (covers.py --json),
// kortelę blogas.html, įrašą sitemap.xml; JSON perkelia į eile/paskelbta/.
// Spausdina "PUBLISHED <slug>" ir "LIKO <n>". Deploy daro scripts/blog-daily.ps1.
// ⚠️ build.py NEleisti: jis pasenęs (v15) ir perrašo gyvą v19 blogą.
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const SITE = path.resolve(HERE, '../..');
const QUEUE = path.join(HERE, 'eile');
const DONE = path.join(QUEUE, 'paskelbta');
const TPL_SLUG = 'svetaine-nerodoma-google';
const CATS = ['Kainos', 'Google matomumas', 'Planavimas', 'Funkcijos', 'Platformos'];
const MONTHS = ['sausio', 'vasario', 'kovo', 'balandžio', 'gegužės', 'birželio', 'liepos', 'rugpjūčio', 'rugsėjo', 'spalio', 'lapkričio', 'gruodžio'];

const today = new Date().toLocaleDateString('sv-SE', { timeZone: 'Europe/Vilnius' }); // YYYY-MM-DD
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const dateLt = (d) => { const [y, m, dd] = d.split('-').map(Number); return `${y} m. ${MONTHS[m - 1]} ${dd} d.`; };
// Windows checkout duoda CRLF, o žemiau esantys šablonai ieško \n (12-26 pataisa: dėl to krito paleidimas iš PC)
const read = (f) => fs.readFileSync(f, 'utf8').replace(/\r\n/g, '\n');
const write = (f, s) => fs.writeFileSync(f, s, 'utf8');
function replaceOnce(s, re, to) {
  if (!re.test(s)) throw new Error(`nerasta: ${re}`);
  return s.replace(re, () => to);
}

fs.mkdirSync(DONE, { recursive: true });
const queue = fs.readdirSync(QUEUE).filter((f) => f.endsWith('.json'))
  .map((f) => ({ f: path.join(QUEUE, f), q: JSON.parse(read(path.join(QUEUE, f))) }))
  .sort((a, b) => a.q.date.localeCompare(b.q.date));
const due = queue.find(({ q }) => q.date <= today);
if (!due) { console.log(`NOTHING_DUE\nLIKO ${queue.length}`); process.exit(0); }
const { f: qFile, q } = due;

// ── patikra: blogas straipsnis geriau nei joks ──
for (const k of ['slug', 'date', 'cat', 'title', 'seo_title', 'desc', 'card', 'tldr', 'body', 'cover']) if (!q[k]) throw new Error(`${q.slug}: trūksta ${k}`);
if (!/^[a-z0-9-]+$/.test(q.slug)) throw new Error(`blogas slug: ${q.slug}`);
if (!CATS.includes(q.cat)) throw new Error(`bloga kategorija: ${q.cat}`);
const outFile = path.join(SITE, 'blogas', `${q.slug}.html`);
if (fs.existsSync(outFile)) throw new Error(`jau yra: ${outFile}`);

// ── viršelis ──
execFileSync('python', ['-I', '-X', 'utf8', path.join(HERE, 'covers.py'), '--json', qFile], { stdio: 'inherit' });
const img = `/blogas/img/${q.slug}.webp`;
if (!fs.existsSync(path.join(SITE, img))) throw new Error('viršelis nesukurtas');

// ── straipsnio puslapis ──
const words = q.body.replace(/<[^>]+>/g, ' ').split(/\s+/).filter(Boolean).length;
const mins = Math.max(1, Math.round(words / 200));
const url = `https://karylo.lt/blogas/${q.slug}`;
const tpl = read(path.join(SITE, 'blogas', `${TPL_SLUG}.html`));
const ld = {
  '@context': 'https://schema.org', '@type': 'BlogPosting', headline: q.title, description: q.desc,
  image: `https://karylo.lt${img}`, datePublished: q.date, dateModified: q.date, articleSection: q.cat,
  inLanguage: 'lt-LT', wordCount: words, author: { '@type': 'Person', name: 'Ignas' },
  publisher: { '@type': 'Organization', name: 'Karylo', url: 'https://karylo.lt/', logo: { '@type': 'ImageObject', url: 'https://karylo.lt/karylo_og_1200x630.png' } },
  mainEntityOfPage: { '@type': 'WebPage', '@id': url },
};

// susiję: nurodyti arba 4 naujausi iš blogas.html
let index = read(path.join(SITE, 'blogas.html'));
const cards = [...index.matchAll(/<a class="bcard" href="\/blogas\/([a-z0-9-]+)"[\s\S]*?<h2>([\s\S]*?)<\/h2>/g)].map((m) => ({ slug: m[1], h: m[2] }));
const rel = (q.related?.length ? q.related.map((s) => cards.find((c) => c.slug === s)).filter(Boolean) : cards).slice(0, 4);

const postEnd = tpl.match(/    <section class="post-end"[\s\S]*?<\/section>\n/)[0];
const article = `<article class="post">
  <div class="post-col">
    <a class="post-back" href="/blogas">← <span data-en="blog">blogas</span></a>
    <h1>${esc(q.title)}</h1>
    <div class="post-meta"><span class="pm-cat">${q.cat}</span><span aria-hidden="true">·</span><span>Ignas</span><span aria-hidden="true">·</span><time datetime="${q.date}">${dateLt(q.date)}</time><span aria-hidden="true">·</span><span>${mins} min. skaitymo</span></div>
    <figure class="post-cover"><img src="${img}" alt="${esc(q.title)}: iliustracija" width="1600" height="900" fetchpriority="high"></figure>
    <aside class="tldr" aria-label="Trumpai">
      <span class="tldr-t">trumpai</span>
      <ul>
${q.tldr.map((t) => `      <li>${t}</li>`).join('\n')}
      </ul>
    </aside>
    <div class="prose">
${q.body.trim()}
    </div>
${postEnd}    <nav class="more" aria-label="Kiti straipsniai">
      <span class="more-t">skaitykite toliau</span>
${rel.map((c) => `    <a href="/blogas/${c.slug}">${c.h}</a>`).join('\n')}
    </nav>
  </div>
</article>`;

let page = tpl;
page = replaceOnce(page, /<title>[^<]*<\/title>/, `<title>${esc(q.seo_title)}</title>`);
page = replaceOnce(page, /<meta name="description" content="[^"]*">/, `<meta name="description" content="${esc(q.desc)}">`);
page = replaceOnce(page, /<meta property="og:title" content="[^"]*">/, `<meta property="og:title" content="${esc(q.seo_title)}">`);
page = replaceOnce(page, /<meta property="og:description" content="[^"]*">/, `<meta property="og:description" content="${esc(q.desc)}">`);
page = replaceOnce(page, /<meta property="article:published_time" content="[^"]*">/, `<meta property="article:published_time" content="${q.date}">`);
page = replaceOnce(page, /<meta property="article:section" content="[^"]*">/, `<meta property="article:section" content="${q.cat}">`);
page = replaceOnce(page, /<script type="application\/ld\+json">[\s\S]*?<\/script>/, `<script type="application/ld+json">\n${JSON.stringify(ld, null, 2)}\n</script>`);
// Šablono nuorodos keičiamos PRIEŠ įdedant straipsnį: jis pats gali turėti nuorodą į šabloninį straipsnį (12-26 pataisa)
page = page.replaceAll(`/blogas/${TPL_SLUG}`, `/blogas/${q.slug}`).replaceAll(`/blogas/img/${TPL_SLUG}.webp`, img);
page = replaceOnce(page, /<article class="post">[\s\S]*?<\/article>/, article);
// LT/EN perjungiklio EN meta: straipsnis tik LT, tai EN = tas pats
page = replaceOnce(page, /en: \{ title: "[^"]*", desc: "[^"]*" \}/, `en: { title: ${JSON.stringify(q.seo_title)}, desc: ${JSON.stringify(q.desc)} }`);
if (/nerodoma Google|Septyni patikrinimai/.test(page.replace(article, ''))) throw new Error('šablono tekstas liko puslapyje');

// ── blogas.html: kortelė + JSON-LD ──
const card = `    <a class="bcard" href="/blogas/${q.slug}" data-cat="${q.cat}">
      <span class="bc-img"><img src="${img}" alt="" width="1600" height="900" loading="eager"></span>
      <span class="bc-txt"><span class="bc-cat">${q.cat}</span>
      <h2>${esc(q.title)}</h2>
      <p>${esc(q.card)}</p>
      <span class="bc-meta"><time datetime="${q.date}">${dateLt(q.date)}</time> · ${mins} min.</span></span>
    </a>
`;
const ldItem = `    {
      "@type": "BlogPosting",
      "headline": ${JSON.stringify(q.title)},
      "url": "${url}",
      "datePublished": "${q.date}",
      "image": "https://karylo.lt${img}",
      "author": {
        "@type": "Person",
        "name": "Ignas"
      }
    },
`;
index = replaceOnce(index, /  <div class="bgrid">\n/, `  <div class="bgrid">\n${card}`);
index = replaceOnce(index, /  "blogPost": \[\n/, `  "blogPost": [\n${ldItem}`);

// ── sitemap ──
let sm = read(path.join(SITE, 'sitemap.xml'));
const smRe = /(<loc>https:\/\/karylo\.lt\/blogas<\/loc>\s*<lastmod>)[^<]*(<\/lastmod>[\s\S]*?<\/url>\n)/;
if (!smRe.test(sm)) throw new Error('sitemap: nerastas /blogas įrašas');
sm = sm.replace(smRe, (_, a, b) => `${a}${today}${b}  <url>\n    <loc>${url}</loc>\n    <lastmod>${today}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>\n`);

write(outFile, page);
write(path.join(SITE, 'blogas.html'), index);
write(path.join(SITE, 'sitemap.xml'), sm);
fs.renameSync(qFile, path.join(DONE, path.basename(qFile)));
console.log(`PUBLISHED ${q.slug}\nLIKO ${queue.length - 1}`);
