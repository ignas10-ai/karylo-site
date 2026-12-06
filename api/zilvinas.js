// ElevenLabs post-call webhook (AI skambintojas Žilvinas) -> sutiko: Zadarma SMS su nuoroda; svarbu: Telegram Ignui.
// Veikia debesyje, Igno kompas nereikalingas. Env: ELEVENLABS_WEBHOOK_SECRET, ZADARMA_API_KEY, ZADARMA_API_SECRET, TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID.
// ponytail: „neskambinti“ sąrašas tik Telegram'e (be DB) — prieš kitą kampaniją numerius išmesti ranka; DB, kai skambinsim šimtais.
const crypto = require('crypto');
const AGENT = 'agent_3801m81xw8fpfed99tdscvhnyptn';

const raw = req => new Promise((ok, no) => { let d = ''; req.on('data', c => (d += c)); req.on('end', () => ok(d)); req.on('error', no); });

function validSig(header, body) {
  const s = process.env.ELEVENLABS_WEBHOOK_SECRET;
  if (!s || !header) return false;
  const p = Object.fromEntries(header.split(',').map(x => x.split('=')));
  if (!p.t || !p.v0 || Math.abs(Date.now() / 1000 - Number(p.t)) > 1800) return false;
  const want = crypto.createHmac('sha256', s).update(`${p.t}.${body}`).digest('hex');
  return want.length === p.v0.length && crypto.timingSafeEqual(Buffer.from(want), Buffer.from(p.v0));
}

async function zadarma(method, params) {
  const q = new URLSearchParams(Object.entries(params).sort(([a], [b]) => a.localeCompare(b))).toString();
  const md5 = crypto.createHash('md5').update(q).digest('hex');
  const hex = crypto.createHmac('sha1', process.env.ZADARMA_API_SECRET).update(method + q + md5).digest('hex');
  const r = await fetch('https://api.zadarma.com' + method, { method: 'POST', body: q,
    headers: { 'Content-Type': 'application/x-www-form-urlencoded', Authorization: `${process.env.ZADARMA_API_KEY}:${Buffer.from(hex).toString('base64')}` } });
  return r.json();
}

const tg = text => fetch(`https://api.telegram.org/bot${process.env.TELEGRAM_BOT_TOKEN}/sendMessage`, {
  method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ chat_id: process.env.TELEGRAM_CHAT_ID, text }) });

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).end();
  const body = await raw(req);
  if (!validSig(req.headers['elevenlabs-signature'], body)) return res.status(401).end();
  let e; try { e = JSON.parse(body); } catch { return res.status(400).end(); }
  const d = e.data || {};
  if (d.agent_id !== AGENT) return res.status(200).json({ skip: true });
  const dyn0 = d.conversation_initiation_client_data?.dynamic_variables || {};
  const nr0 = dyn0.nr ? `${dyn0.nr}/${dyn0.viso} · ` : '';
  if (e.type === 'call_initiation_failure') {
    await tg(`☎ ${nr0}${dyn0.imone || ''}\n📵 Neatsiliepė / nepavyko (${d.failure_reason || 'nežinoma'})`);
    return res.status(200).json({ ok: true });
  }
  if (e.type !== 'post_call_transcription') return res.status(200).json({ skip: true });

  const v = Object.fromEntries(Object.entries(d.analysis?.data_collection_results || {}).map(([k, x]) => [k, x.value]));
  const pc = d.metadata?.phone_call || {};
  const dyn = d.conversation_initiation_client_data?.dynamic_variables || {};
  const tel = String(pc.external_number || dyn.system__called_number || '').replace(/\D/g, '');
  const imone = dyn.imone || '';
  const sek = d.metadata?.call_duration_secs || 0;

  let rez = null;
  if (v.nebeskambinti) rez = '⛔ NESKAMBINTI daugiau';
  else if (v.sms_sutikimas && /^[^@\s]+@[^@\s]+\.[a-z]{2,}$/i.test(String(v.el_pastas || '').trim())) {
    const to = String(v.el_pastas).trim().toLowerCase();
    const link = `https://karylo.lt/pavyzdys?t=${tel}`;
    const html = `<p>Sveiki${v.vardas ? ', ' + v.vardas : ''},</p>
<p>čia Ignas iš svetainių studijos Karylo. Kaip sutarėme telefonu, nemokamai paruošiu, kaip galėtų atrodyti nauja ${imone ? '<b>' + imone.replace(/[<>&]/g, '') + '</b> ' : 'jūsų '}svetainė.</p>
<p>Kad pavyzdys būtų tikslesnis, atsakykite į šį laišką: kokias paslaugas svarbiausia parodyti ir ar turite darbų nuotraukų. Arba užpildykite trumpą formą (1 min.): <a href="${link}">${link}</a></p>
<p>Pavyzdys nieko nekainuoja ir nieko neįpareigoja.</p>
<p>Ignas<br>Karylo · karylo.lt · +370 609 25279</p>`;
    const r = await fetch('https://api.resend.com/emails', { method: 'POST',
      headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${process.env.RESEND_API_KEY}` },
      body: JSON.stringify({ from: 'Ignas iš Karylo <ignas@karylo.eu>', reply_to: 'info@karylo.lt', to: [to],
        subject: 'Nemokamas svetainės pavyzdys – kaip sutarėme telefonu', html }) });
    rez = r.ok ? `✅ SUTIKO, laiškas išsiųstas → ${to}` : `⚠️ Sutiko, bet laiško klaida (${r.status}): ${(await r.text()).slice(0, 150)}\nEl. paštas: ${to}`;
  } else if (v.sms_sutikimas || v.domisi || v.laikas) {
    // 11-24: pagrindinis kelias — Ignas perskambina pats (be SMS/el. pašto rašybos balsu)
    rez = `📞 PERSKAMBINK${v.laikas ? ' – ' + v.laikas : ''}`;
  } else if (false) {
    // ponytail: Zadarma draudžia nuorodas SMS į LT ir siuntėjas „Teamsale“ → SMS siunčia Ignas iš savo telefono (tekstas paruoštas).
    // Automatinis SMS, kai bus tiekėjas su nuorodomis + siuntėju „Karylo“ (Messente / smsapi). zadarma() palikta tam atvejui.
    const sms = `Sveiki${v.vardas ? ', ' + v.vardas : ''}! Čia Ignas iš Karylo, kaip sutarėme telefonu. Nemokamam jūsų svetainės pavyzdžiui įrašykite el. paštą čia: https://karylo.lt/pavyzdys?t=${tel}`;
    rez = `✅ SUTIKO → išsiųsk SMS iš savo telefono į +${tel}:\n\n${sms}\n`;
  } else if (v.laikas) rez = '📅 Prašo perskambinti';
  else if (v.domisi) rez = '🤔 Domisi, bet SMS nesutiko';
  else if (sek < 15) rez = '📵 Neatsiliepė / iškart padėjo';
  else rez = '❌ Nesidomi';

  // ponytail: pranešam apie KIEKVIENĄ skambutį (Ignas nori matyti eigą 1/19, 2/19...); jei per daug triukšmo — tik ✅📅⛔
  const end = ''; // ponytail: 🏁 išimtas — ElevenLabs skambina ne eilės tvarka, nr===viso ≠ paskutinis
  await tg(`☎ ${nr0}${imone} +${tel}\n${rez}${v.santrauka ? '\n📝 ' + v.santrauka : ''}${v.vardas ? '\nVardas: ' + v.vardas : ''}${v.laikas ? '\nKada: ' + v.laikas : ''}${dyn.svetaine ? '\nSvetainė: ' + dyn.svetaine : ''}\nTrukmė: ${sek}s${end}`);
  return res.status(200).json({ ok: true, rez });
};
