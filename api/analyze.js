// Vercel Serverless Function — nemokama svetainės analizė per Google PageSpeed Insights.
//
// Reikia env var PAGESPEED_API_KEY (Google Cloud Console → įjungti „PageSpeed Insights API"
// → Credentials → API key). Raktas NEMOKAMAS ir nereikalauja billing'o: 25 000 užklausų/parą.
//
// SVARBU: bekaktė (keyless) PSI prieiga nebeveikia — Google bendram anoniminiam projektui
// nustatė dienos kvotą 0 (patikrinta 2026-08-17: HTTP 429, quota_limit_value "0").
// Todėl raktas privalomas; be jo funkcija grąžina 503 not_configured.

const TTL_MS = 10 * 60 * 1000;

// ponytail: paprastas Map, ne išorinis cache. Vercel funkcijos yra stateless per instanciją,
// tad tai dedupina užklausas tik viename „šiltame" konteineryje, ne globaliai. Šitam srautui
// to užtenka — jei kada matysis, kad PSI kvota tirpsta, tada Upstash/Vercel KV.
const cache = new Map();

const CATEGORIES = {
  performance: "performance",
  seo: "seo",
  accessibility: "accessibility",
  "best-practices": "bestPractices",
};

const ALL_CATS = Object.keys(CATEGORIES);

// ponytail: vienas PSI bandymas, be atsarginių. Išmatuota 2026-09-27: PSI net greitai
// svetainei atsako per ~20-25 s, tad bet koks „pakartojimas" iš likusio biudžeto (12-16 s)
// garantuotai neįtelptų — tik be reikalo atimtų laiką iš pirmo bandymo. Jei kada
// maxDuration bus > 60 s, tada verta grįžti prie dviejų bandymų.

// Pigus pre-flight. Neegzistuojantis domenas (klientas suklydo rašydamas) PSI'uje kabo
// visą biudžetą ir grąžina „per lėta" — o tai netiesa. DNS klaida čia grįžta per <1 s.
// Bet koks HTTP atsakymas, net 403/500, laikomas „svetainė yra" — dalis serverių
// tiesiog neatsako botams, tad sprendimą paliekam PSI.
async function reachable(target) {
  try {
    const r = await fetch(target, {
      redirect: "follow",
      signal: AbortSignal.timeout(8000),
      headers: { "user-agent": "Mozilla/5.0 (compatible; KaryloAnalyzer/1.0; +https://karylo.lt/analize)" },
    });
    if (r.body) r.body.cancel().catch(() => {}); // turinio nereikia, tik ar atsako
    return true;
  } catch (err) {
    // Timeout = lėta, bet gyva. Būtent tokios svetainės mums ir įdomios — praleidžiam į PSI.
    return !!(err && err.name === "TimeoutError");
  }
}

function psiUrl(target, apiKey, cats) {
  const api = new URL("https://www.googleapis.com/pagespeedonline/v5/runPagespeed");
  api.searchParams.set("url", target);
  for (const c of cats) api.searchParams.append("category", c);
  api.searchParams.set("strategy", "mobile"); // tik mobilus — pusė kvotos, ir tai svarbiausias vaizdas
  api.searchParams.set("locale", "lt"); // Lighthouse turi lietuvišką vertimą — pavadinimai ateina LT
  api.searchParams.set("key", apiKey);
  return api;
}

// Priimam ir „tavosvetaine.lt", ir pilną adresą. Grąžinam normalizuotą URL arba null.
// Tai pagrindinis „low api eating" saugiklis — šiukšlės nepasiekia PSI.
function normalizeUrl(raw) {
  if (typeof raw !== "string") return null;
  const s = raw.trim();
  if (!s || s.length > 300) return null;

  let u;
  try {
    u = new URL(/^https?:\/\//i.test(s) ? s : "https://" + s);
  } catch {
    return null;
  }
  if (u.protocol !== "http:" && u.protocol !== "https:") return null;

  const host = u.hostname.toLowerCase();
  // Reikia realaus viešo domeno. localhost, IP ir vidiniai vardai PSI vis tiek neišanalizuos —
  // nedeginam kvotos ir neleidžiam funkcijos naudoti kaip vidinio tinklo skenerio.
  if (!/^[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$/.test(host)) return null;
  if (/\.(local|internal|localhost)$/.test(host)) return null;

  u.hash = "";
  u.username = "";
  u.password = "";
  u.hostname = host;
  return u.toString();
}

function pickScores(lh) {
  const out = {};
  for (const [id, key] of Object.entries(CATEGORIES)) {
    const score = lh.categories && lh.categories[id] && lh.categories[id].score;
    if (typeof score === "number") out[key] = Math.round(score * 100);
  }
  return out;
}

// Lighthouse aprašymai yra markdown su „Learn more" nuorodomis — verčiam į pliką tekstą.
function plain(md, limit) {
  const t = String(md || "")
    .replace(/\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/[`*_]/g, "")
    .replace(/https?:\/\/\S+/g, "")
    .replace(/\s+/g, " ")
    .trim();
  return t.length > limit ? t.slice(0, limit - 1).trimEnd() + "…" : t;
}

// 3 realiausiai skaudantys dalykai. Svoris imamas iš pačių Lighthouse kategorijų (auditRefs),
// tad nieko neišgalvojam ir nepakišam obskūrių diagnostikų vietoj tikrai svarbių.
function pickFindings(lh) {
  const weights = {};
  for (const cat of Object.values(lh.categories || {})) {
    for (const ref of cat.auditRefs || []) {
      if (ref.weight > 0) weights[ref.id] = Math.max(weights[ref.id] || 0, ref.weight);
    }
  }

  return Object.values(lh.audits || {})
    .filter(
      (a) =>
        typeof a.score === "number" &&
        a.score < 0.9 &&
        weights[a.id] &&
        a.details
    )
    .sort((a, b) => weights[b.id] * (1 - b.score) - weights[a.id] * (1 - a.score))
    .slice(0, 3)
    .map((a) => ({
      title: plain(a.title, 110),
      description: plain(a.description, 220),
      savingsMs: Math.round(a.details.overallSavingsMs || 0),
    }));
}

module.exports = async function handler(req, res) {
  if (req.method !== "POST") {
    res.status(405).json({ error: "method_not_allowed" });
    return;
  }

  const apiKey = process.env.PAGESPEED_API_KEY;
  if (!apiKey) {
    res.status(503).json({ error: "not_configured" });
    return;
  }

  let target = normalizeUrl((req.body || {}).url);
  if (!target) {
    res.status(400).json({ error: "invalid_url" });
    return;
  }

  // Pre-flight PRIEŠ cache, nes jis gali pakeisti target (https → http) — kitaip cache
  // raktas būtų ne tas, kurį realiai analizuojam.
  if (!(await reachable(target))) {
    // Dalis LT mažų verslų vis dar be HTTPS (patikrinta 2026-09-27: aveiras.lt atsako tik
    // per http). Tokia svetainė yra gyva ir analizuojama — o pats HTTPS trūkumas išlįs
    // „Techninės kokybės" balo radiniuose, kur jam ir vieta.
    const overHttp = target.startsWith("https://") ? "http://" + target.slice(8) : null;
    if (!overHttp || !(await reachable(overHttp))) {
      res.status(400).json({ error: "unreachable" });
      return;
    }
    target = overHttp;
  }

  const cached = cache.get(target);
  if (cached && Date.now() - cached.at < TTL_MS) {
    res.status(200).json({ ...cached.data, cached: true });
    return;
  }

  try {
    // Laiko biudžetas: 40 s + 16 s < 60 s (vercel.json maxDuration).
    // Laiko biudžetas: 8 s pre-flight + 46 s PSI < 60 s (vercel.json maxDuration).
    const r = await fetch(psiUrl(target, apiKey, ALL_CATS), { signal: AbortSignal.timeout(46000) });
    const data = await r.json().catch(() => null);

    if (!r.ok) {
      const reason = (data && data.error && data.error.errors && data.error.errors[0] || {}).reason || "";
      if (r.status === 429 || reason === "rateLimitExceeded") {
        res.status(429).json({ error: "quota" });
        return;
      }
      if (r.status === 400) {
        // PSI 400 praktiškai visada = nepavyko atidaryti svetainės
        res.status(400).json({ error: "unreachable" });
        return;
      }
      console.error("PSI error:", r.status, data && data.error && data.error.message);
      res.status(502).json({ error: "upstream_error" });
      return;
    }

    const lh = data && data.lighthouseResult;
    if (!lh) {
      res.status(502).json({ error: "upstream_error" });
      return;
    }
    if (lh.runtimeError) {
      console.error("Lighthouse runtimeError:", lh.runtimeError.code);
      res.status(400).json({ error: "unreachable" });
      return;
    }

    const scores = pickScores(lh);
    if (!Object.keys(scores).length) {
      res.status(502).json({ error: "upstream_error" });
      return;
    }

    const payload = {
      url: lh.finalDisplayedUrl || target,
      scores,
      findings: pickFindings(lh),
    };
    // Du skirtingi atvejai, ir jų NEGALIMA sulieti į vieną žinutę:
    //   slow — įsijungė timeout fallback'as, t. y. svetainė realiai per lėta išmatuoti;
    //   perfUnavailable — PSI tiesiog nedavė balo, nors svetainė gali būti visiškai greita.
    // Pirmuoju atveju tai pardavimo argumentas, antruoju — tik Google įrankio riktas.
    // PSI kartkartėmis negrąžina greičio balo ir visiškai greitoms svetainėms (išmatuota
    // 2026-09-27: siauresservisas.lt tas pats URL — 3 kartai be balo, 1 kartas 88).
    // Todėl NEGALIMA rašyti „Jūsų svetainė per lėta" — tai Google įrankio riktas.
    if (typeof scores.performance !== "number") payload.perfUnavailable = true;

    if (cache.size > 200) cache.clear(); // ponytail: primityvus stabdis, kad Map neaugtų be ribų
    cache.set(target, { at: Date.now(), data: payload });

    res.status(200).json(payload);
  } catch (err) {
    if (err && err.name === "TimeoutError") {
      res.status(504).json({ error: "timeout" });
      return;
    }
    console.error("Analyze function error:", err);
    res.status(500).json({ error: "server_error" });
  }
};

// Testams (.render/analyze-selftest.mjs). Vercel'iui nesvarbu — eksportas lieka funkcija.
module.exports._test = { normalizeUrl, pickScores, pickFindings, plain, psiUrl, ALL_CATS, reachable };
