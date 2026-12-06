// Vercel funkcija: /pradekim (ir kitų) formų užklausos -> Telegram (@KaryloBot) + el. laiškas per Resend į info@karylo.lt.
// ponytail: pakeitė FormSubmit (11-06 grąžino 522). Env: TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID, RESEND_API_KEY.
// Sėkmė = bent vienas kanalas pavyko.

const clip = (v, n = 500) => String(v == null ? '' : v).slice(0, n);
const sha = s => require('crypto').createHash('sha256').update(s).digest('hex');

// Meta Conversions API: Lead iš serverio (adblock/iOS/FB naršyklė praryja pixel'į). Env: META_CAPI_TOKEN.
// ponytail: tik kai lankytojas sutiko su slapukais (_ck=yes) – be sutikimo duomenų Meta nesiunčiam (BDAR).
async function capi(req, b) {
  if (!process.env.META_CAPI_TOKEN || b._ck !== 'yes' || !b._eid) return;
  let ph = String(b.Telefonas || '').replace(/\D/g, '');
  if (ph.startsWith('86') && ph.length === 9) ph = '370' + ph.slice(1); // 86xxxxxxx -> 3706xxxxxxx
  const fbclid = b.fbclid && b.fbclid !== '–' ? b.fbclid : '';
  const user_data = {
    ph: ph ? [sha(ph)] : undefined,
    fn: b.Vardas ? [sha(String(b.Vardas).trim().split(' ')[0].toLowerCase())] : undefined,
    fbp: b._fbp || undefined,
    fbc: b._fbc || (fbclid ? `fb.1.${Date.now()}.${fbclid}` : undefined),
    client_ip_address: String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || undefined,
    client_user_agent: req.headers['user-agent'] || undefined,
  };
  const r = await fetch(`https://graph.facebook.com/v21.0/2264502340971809/events?access_token=${process.env.META_CAPI_TOKEN}`, {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ data: [{ event_name: 'Lead', event_time: Math.floor(Date.now() / 1000), event_id: clip(b._eid, 64),
      action_source: 'website', event_source_url: clip(b._url, 500), user_data }] }),
  });
  if (!r.ok) console.error('CAPI', r.status, await r.text());
}

module.exports = async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ success: false });
  let b = req.body || {};
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch { b = {}; } }
  const subject = clip(b._subject || 'Karylo leadas', 120);
  const rows = Object.entries(b).filter(([k]) => !k.startsWith('_')).slice(0, 30).map(([k, v]) => [clip(k, 40), clip(v)]);
  if (!rows.length) return res.status(400).json({ success: false });
  const text = subject + '\n\n' + rows.map(([k, v]) => `${k}: ${v}`).join('\n');
  const esc = s => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

  const tg = fetch(`https://api.telegram.org/bot${process.env.TELEGRAM_BOT_TOKEN}/sendMessage`, {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ chat_id: process.env.TELEGRAM_CHAT_ID, text: '🔥 ' + text }),
  }).then(r => r.ok);
  const mail = fetch('https://api.resend.com/emails', {
    method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${process.env.RESEND_API_KEY}` },
    body: JSON.stringify({ from: 'Karylo formos <formos@karylo.eu>', to: ['info@karylo.lt'], subject,
      html: '<table cellpadding="6">' + rows.map(([k, v]) => `<tr><td><b>${esc(k)}</b></td><td>${esc(v)}</td></tr>`).join('') + '</table>' }),
  }).then(r => r.ok);

  // + CRM (crm.karylo.lt/api/intake) sukuria aktyvų leadą. Be INTAKE_SECRET nieko nedaro; klaida formos neįtakoja.
  const crm = process.env.INTAKE_SECRET
    ? fetch('https://crm.karylo.lt/api/intake', {
        method: 'POST', headers: { 'Content-Type': 'application/json', 'x-intake-secret': process.env.INTAKE_SECRET },
        body: JSON.stringify(b), signal: AbortSignal.timeout(8000),
      }).then(r => { if (!r.ok) console.error('CRM intake', r.status); })
    : null;

  const [t, m] = await Promise.allSettled([tg, mail, capi(req, b), crm]);
  const ok = (t.status === 'fulfilled' && t.value) || (m.status === 'fulfilled' && m.value);
  res.status(ok ? 200 : 502).json({ success: ok, telegram: t.value === true, email: m.value === true });
};
