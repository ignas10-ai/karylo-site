"""v15 apvalkalas subpuslapių turiniui (main.pg). Dedamas po scope'into seno CSS – perrašo jį v15 kalba:
šiltas „aušros“ hero, Fraunces H1, Familjen Grotesk, šviesios kortelės (#faf8f4), balta kaina su šiltu viršumi,
apvalūs mygtukai, persikiniai akcentai. Spalvos/matmenys – tie patys tokenai kaip v15 (css_a..d)."""
SKIN = r"""
/* ═══ v15 apvalkalas subpuslapiams ═══ */
main.pg{--bg:#fff;--gray:var(--soft);--gray-2:#ececf0;--ink:#111;--ink-2:#45454a;--ink-3:#6b6b70;--ink-body:#3f3f46;
  --line:rgba(17,17,17,.09);--line-2:rgba(17,17,17,.18);--dark:#111;--dark-2:#1c1c1f;--green:#22a35a;--wrap:1200px;
  --r-sm:10px;--r:14px;--r-card:24px;--r-big:32px;
  --sh-card:0 0 0 1px rgba(17,17,17,.06);--sh-card-h:0 0 0 1px rgba(17,17,17,.08),0 18px 36px -22px rgba(90,55,25,.35);
  --sh-shot:0 0 0 1px rgba(17,17,17,.06),0 24px 48px -28px rgba(60,40,20,.35);
  display:block;font-family:var(--sans);color:var(--ink)}
main.pg .wrap{max-width:var(--wrap);padding:0 var(--gut)}
main.pg h1,main.pg h2,main.pg h3,main.pg h4{font-family:var(--sans);font-weight:600;letter-spacing:-0.03em;line-height:1.1;text-transform:none}
/* turinys rašytas mažosiomis (senas dizainas jas priverstinai mažino) – v15 rašo sakinio pradžią didžiąja */
main.pg :is(h1,h2,h3,h4,p,li,.chip-mini,.lab,.sl,.k,.v,.ps-title,.ps-when,.pc-label,.pc-note,.pc-from,.work-tag,.tldr-t,.more-t,
  .an-label,.cs-label,.cs-where,.toc-lab,.rc-label,.cl-label,.res-src,.mn-k,.s-name,.s-verdict,.f-title,.ar-name,.ar-desc,.eb-sub,.h-note,.cs-num)::first-letter,
main.pg :is(.btn,.chip-pill,.cat-chip,.spec-cta,.cs-open,.post-back,.pc-go) > span:not(.dot):first-of-type::first-letter,main.pg .chip-pill > span:not(.dot)::first-letter{text-transform:uppercase}
main.pg :is(.btn,.chip-pill,.cat-chip,.spec-cta,.cs-open,.post-back,.pc-go) > span:not(.dot){display:inline-block}
main.pg .chip-mini{display:inline-block}
main.pg .h-note{font-size:16px;line-height:1.6;color:var(--ink-3);max-width:440px;text-align:right}
main.pg .sec-head{margin-bottom:40px;gap:48px}
main.pg .sec-head h2,main.pg .contact-grid h2,main.pg .proof-solo h2,main.pg .proof-grid h2,main.pg .faq-left h2,main.pg .honest h2,main.pg .res-head h2{font-size:clamp(30px,3vw,38.4px);line-height:1.08}
main.pg .sec{padding:104px 0}
main.pg .sec-gray{background:var(--soft)}
main.pg a:not(.btn):not(.work):not(.cat-chip):not(.spec-cta):not(.contact-row):not(.post-card):not(.cs-open):not(.client-domain):not(.cs-list-row):not([class*="more"]):not(.post-back):not(.doc-back):focus-visible{outline-offset:2px}

/* ── mygtukai = v15 ── */
main.pg .btn{height:48px;padding:0 24px;border-radius:999px;font-size:16px;font-weight:600;letter-spacing:-0.01em;gap:9px;text-transform:none;box-shadow:none;border:0;
  transition:transform var(--duration-fast) var(--ease),background var(--duration-quick) ease,box-shadow var(--duration-quick) ease}
main.pg .btn svg{width:17px;height:17px;stroke-width:1.8}
main.pg .btn:hover{transform:translateY(-2px)}
main.pg .btn-dark{background:var(--ink);color:#fff}
main.pg .btn-dark:hover{background:#2a2a2a}
main.pg .btn-grad{background:var(--grad);color:var(--ink);box-shadow:inset 0 0 0 1px rgba(255,255,255,.6),0 8px 22px -10px rgba(190,110,60,.5)}
main.pg .btn-grad:hover{background:var(--grad)}
main.pg .btn-line{background:#fff;color:var(--ink);box-shadow:0 0 0 1px var(--line-2)}
main.pg .btn-line:hover{background:#fff;box-shadow:0 0 0 1.5px var(--ink)}

/* ── pill'ai ── */
main.pg .chip-pill{display:inline-flex;align-items:center;gap:10px;height:38px;padding:0 16px 0 14px;border-radius:999px;background:#fff;
  box-shadow:0 0 0 1px #e8e2d9;border:0;font-size:14px;font-weight:500;color:var(--ink-2);letter-spacing:0;text-transform:none}
main.pg .chip-pill .dot{position:relative;width:8px;height:8px;border-radius:50%;background:#22a35a;flex:none;box-shadow:none}
main.pg .chip-pill .dot::after{content:"";position:absolute;inset:0;border-radius:50%;background:inherit;animation:pulse 2s ease-out infinite}
main.pg .chip-mini{height:auto;line-height:1.3;padding:5px 12px;border-radius:999px;font-size:13px;font-weight:600;color:var(--accent-ink);
  background:var(--accent-soft);box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--accent-strong) 22%,transparent);border:0;white-space:nowrap}
main.pg .hero-facts,main.pg .cs-hero-facts{display:flex;flex-wrap:wrap;gap:8px;margin-top:26px}
main.pg .hero-facts .chip-mini,main.pg .cs-hero-facts .chip-mini{height:36px;line-height:36px;padding:0 14px;background:#fff;color:var(--ink);font-size:14px;
  box-shadow:0 0 0 1px var(--line),0 4px 12px -8px rgba(17,17,17,.25)}

/* ── HERO: v15 „aušra“ (persikas viršuje -> balta) + blankus taškų tinklelis ── */
main.pg :is(.page-hero,.works-hero,.cs-hero,.an-hero,.blog-hero){position:relative;isolation:isolate;overflow:hidden;
  padding:150px 0 96px;background:linear-gradient(180deg,#fde8d7 0%,#fff6ee 52%,#fff 100%)}
main.pg :is(.page-hero,.works-hero,.cs-hero,.an-hero,.blog-hero)::before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;
  background-image:radial-gradient(rgba(217,104,58,.16) 1px,transparent 1.4px);background-size:22px 22px;
  -webkit-mask-image:radial-gradient(55% 50% at 30% 38%,#000 0%,transparent 100%);mask-image:radial-gradient(55% 50% at 30% 38%,#000 0%,transparent 100%)}
main.pg :is(.page-hero,.works-hero,.cs-hero,.an-hero,.blog-hero)::after{content:"";position:absolute;z-index:-1;right:-12%;top:8%;width:min(620px,52vw);height:80%;
  border-radius:50%;filter:blur(70px);opacity:.45;pointer-events:none;background:radial-gradient(closest-side,var(--coral),rgba(255,181,158,0))}
main.pg :is(.page-hero,.cs-hero,.an-hero,.blog-hero) h1,main.pg .doc-col h1,main.pg .post h1{font-family:var(--serif);font-weight:700;
  letter-spacing:-0.035em;line-height:1.02;font-size:clamp(42px,5.4vw,70px);margin:26px 0 22px;font-synthesis:none}
main.pg .doc-col h1,main.pg .post h1{font-size:clamp(36px,4.4vw,54px);line-height:1.06}
main.pg :is(.page-hero,.cs-hero,.an-hero,.blog-hero) .lead{font-size:18.5px;line-height:1.6;color:var(--ink-2);max-width:620px}
main.pg :is(.page-hero,.cs-hero) .actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:32px}
main.pg .ph-grid,main.pg .cs-hero-grid,main.pg .an-grid{gap:56px;align-items:center}
/* hero be dešinės kortelės (kainos) – centruotas kaip titulinis */
main.pg .page-hero:not(:has(.spec-card)){text-align:center}
main.pg .page-hero:not(:has(.spec-card)) :is(.lead,h1){margin-left:auto;margin-right:auto}
main.pg .page-hero:not(:has(.spec-card)) :is(.actions,.hero-facts){justify-content:center}
main.pg .page-hero:not(:has(.spec-card))::before{-webkit-mask-image:radial-gradient(52% 46% at 50% 36%,#000 0%,transparent 100%);mask-image:radial-gradient(52% 46% at 50% 36%,#000 0%,transparent 100%)}
main.pg .blog-hero{text-align:center}
main.pg .blog-hero .lead{margin:0 auto}
main.pg section.blog-hero .wrap>h1{max-width:900px;margin-left:auto;margin-right:auto;text-wrap:balance}

/* hero kortelė (sodybai / 2026 ...) = v15 kainos kortelė su šiltu viršumi */
main.pg .spec-card,main.pg .cs-list,main.pg .an-what{position:relative;overflow:hidden;background:#fff;color:var(--ink);border:0;border-radius:32px;padding:44px 30px 26px;
  box-shadow:0 0 0 1px rgba(17,17,17,.06),0 34px 50px -34px rgba(130,80,40,.45)}
main.pg .spec-card::before,main.pg .cs-list::before,main.pg .an-what::before{content:"";position:absolute;left:0;right:0;top:0;height:10px;background:var(--grad)}
main.pg .spec-head,main.pg .cs-list-head,main.pg .an-what-head{border-color:var(--line);color:var(--ink-3)}
main.pg .spec-head .sl,main.pg .cs-list-head .sl{display:inline-block;padding:5px 14px;border-radius:999px;background:var(--grad);color:var(--ink);font-size:14px;font-weight:600}
main.pg .spec-row,main.pg .cs-list-row,main.pg .an-what-row{border-color:var(--line)}
main.pg .spec-row .k,main.pg .cs-list-row .k{color:var(--ink-2);font-size:15px}
main.pg .spec-row .v,main.pg .cs-list-row .v{color:var(--ink);font-weight:600;font-size:16px;letter-spacing:-0.02em}
main.pg .spec-cta{margin-top:18px;display:flex;justify-content:space-between;align-items:center;height:50px;padding:0 20px;border-radius:999px;
  background:var(--ink);color:#fff;font-size:15px;font-weight:600;transition:transform var(--duration-fast) var(--ease)}
main.pg .spec-cta:hover{transform:translateY(-2px);background:#2a2a2a}
"""
SKIN += r"""
/* ── kortelės: šviesios kaip v15 „Kas įskaičiuota“ ── */
main.pg :is(.pcard,.extras-box,.c4,.mn,.toc-card,.tldr,.real-card,.doc-callout,.doc-contact,.score-card,.findings,.honest){background:#faf8f4;
  border:1px solid rgba(17,17,17,.07);border-radius:24px;box-shadow:none}
main.pg .sec-gray :is(.pcard,.extras-box,.c4,.mn){background:#fff}
main.pg :is(.pcard,.c4):hover{transform:translateY(-2px);box-shadow:0 18px 36px -24px rgba(90,55,25,.35)}
main.pg .pcard{padding:30px 28px;transition:transform var(--duration-fast) var(--ease),box-shadow var(--duration-fast) ease}
main.pg .pcard h3,main.pg .extras-box h3,main.pg .c4 h3,main.pg .mn h3{font-size:19px;letter-spacing:-0.02em;line-height:1.25}
main.pg .pcard>p,main.pg .c4 p,main.pg .mn p,main.pg .eb-sub{font-size:15.5px;line-height:1.6;color:#555}
main.pg .extras-box{padding:32px 30px}
main.pg .c4 .ic,main.pg .addon-row .ic,main.pg .an-what-row .ic{background:#fbefe1;color:#8a4a20;border-radius:14px;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.7)}
main.pg :is(.incl-list,.pc-list) li{font-size:15px;line-height:1.45;color:var(--ink-2)}
main.pg :is(.incl-list,.pc-list) svg{stroke:#2f8a55;stroke-width:2.2;color:#2f8a55}
main.pg .incl-list b{color:var(--ink);font-weight:600}

/* ── kainos = v15 .price / .price-main ── */
main.pg .price-card{background:#fff;color:var(--ink);border:0;border-radius:32px;padding:38px 32px 32px;box-shadow:0 0 0 1px rgba(17,17,17,.06)}
main.pg .sec-gray .price-card{box-shadow:0 0 0 1px rgba(17,17,17,.06),0 20px 40px -32px rgba(60,40,20,.3)}
main.pg .price-card.feat{position:relative;overflow:hidden;padding-top:46px;box-shadow:0 0 0 1px rgba(17,17,17,.06),0 34px 50px -34px rgba(130,80,40,.45)}
main.pg .price-card.feat::before{content:"";position:absolute;left:0;right:0;top:0;height:10px;background:var(--grad)}
main.pg .price-card.feat .pc-top h3{padding:5px 14px;border-radius:999px;background:var(--grad)}
main.pg .pc-top h3{font-size:19px;letter-spacing:-0.02em}
main.pg :is(.pc-price,.pc-range){font-size:40px;font-weight:600;letter-spacing:-0.045em;line-height:1;color:var(--ink)}
main.pg .pc-range .cur{font-size:.7em;margin-left:3px;color:var(--ink)}
main.pg :is(.pc-from,.pc-note){color:var(--ink-3);font-size:14px}
main.pg .pc-desc{color:var(--ink-2);font-size:15px;line-height:1.6}
main.pg .pc-line{background:var(--line);height:1px}
main.pg .tiers-note,main.pg .proof-note,main.pg .works-note,main.pg .eb-note,main.pg .res-note{color:var(--ink-3);font-size:14.5px;line-height:1.6}
main.pg .price-strip{background:#fff;border-radius:999px;box-shadow:0 0 0 1px var(--line),0 6px 16px -12px rgba(17,17,17,.3);color:var(--ink)}
main.pg .price-strip .ic{background:#fbefe1;color:#8a4a20}
main.pg .addon-row{border-color:var(--line)}
main.pg .ar-price{color:var(--ink);font-weight:600}
main.pg .ar-desc{color:var(--ink-3)}

/* ── „kaip tai vyksta“ / mokėjimas ── */
main.pg .pay-card{background:#fff;color:var(--ink);border:0;border-radius:32px;padding:34px 30px;box-shadow:0 0 0 1px rgba(17,17,17,.06),0 30px 50px -36px rgba(130,80,40,.4)}
main.pg .pay-card>.pc-label{color:var(--ink-3);font-size:14px;font-weight:600}
main.pg .pay-step{border-color:var(--line)}
main.pg .ps-num{width:34px;height:34px;border-radius:50%;background:var(--accent-soft);color:var(--accent-ink);font-weight:700;font-size:14px;
  box-shadow:inset 0 0 0 1px color-mix(in srgb,var(--accent-strong) 22%,transparent);display:grid;place-items:center;flex:none}
main.pg .ps-title{color:var(--ink);font-weight:600}
main.pg .ps-when{color:var(--ink-3)}
main.pg .ps-amount{color:var(--ink);font-weight:600}
main.pg .pay-foot{color:var(--ink-3);border-color:var(--line)}
main.pg .pay-grid:not(:has(.price-card)){grid-template-columns:1fr;max-width:760px;margin:0 auto}

/* ── kontaktai ── */
main.pg .contact-card{background:#fff;border:0;border-radius:32px;padding:10px 26px;box-shadow:0 0 0 1px rgba(17,17,17,.06),0 34px 50px -34px rgba(130,80,40,.4)}
main.pg .sec-gray .contact-card{box-shadow:0 0 0 1px rgba(17,17,17,.06)}
main.pg .contact-row{border-color:var(--line)}
main.pg .contact-row .ic{background:#fbefe1;color:#8a4a20;border-radius:50%}
main.pg .contact-row .lab{color:var(--ink-3)}
main.pg .contact-row .val{color:var(--ink);font-weight:600}
main.pg #kontaktai{background:radial-gradient(60% 70% at 0% 100%,#fff0e2 0%,transparent 70%),radial-gradient(50% 60% at 100% 10%,#ffe8de 0%,transparent 70%)}

/* ── DUK = v15 ── */
main.pg .faq-grid{grid-template-columns:minmax(260px,380px) 1fr;gap:40px 72px;margin-top:0}
main.pg .faq-left p{color:var(--ink-3);font-size:16px;line-height:1.6}
main.pg .faq-left .btn{margin-top:22px}
main.pg .faq-item{border-top:1px solid var(--line);border-bottom:0;background:none;border-radius:0;padding:0;box-shadow:none}
main.pg .faq-list .faq-item:last-child{border-bottom:1px solid var(--line)}
main.pg .faq-q{padding:17px 0;font-size:16.5px;font-weight:600;letter-spacing:-0.01em;color:var(--ink);text-transform:none}
main.pg .faq-q > span:first-child{display:block}
main.pg .faq-q > span:first-child::first-letter{text-transform:uppercase}
main.pg .faq-icon{width:30px;height:30px;border-radius:50%;background:#fbefe1;color:#8a4a20;border:0}
main.pg .faq-item.open .faq-icon{transform:rotate(45deg);background:var(--sand)}
main.pg .faq-a-inner{padding:0 46px 18px 0;font-size:15.5px;line-height:1.6;color:var(--ink-2)}

/* ── tamsūs CTA blokai -> v15 šilta panelė (kaip „Kaip Jūsų svetainė atrodo telefone?“) ── */
main.pg :is(.your-site,.post-end,.res-cta,.proof-solo,.works-cta){background:var(--grad-soft);color:var(--ink);border:0;border-radius:40px;
  box-shadow:inset 0 0 0 1px rgba(255,255,255,.7),0 40px 70px -50px rgba(110,70,30,.4)}
main.pg :is(.your-site,.post-end,.res-cta,.proof-solo) :is(h2,h3){color:var(--ink)}
main.pg :is(.your-site,.post-end,.res-cta,.proof-solo) p{color:var(--ink-2)}
main.pg .proof-solo{padding:56px 40px;text-align:center}
main.pg .proof-solo p{margin-left:auto;margin-right:auto}
main.pg .post-end{padding:40px 36px}
"""
SKIN += r"""
/* ── darbai ── */
main.pg .works-hero{padding-bottom:64px}
main.pg .works-h1{font-family:var(--serif);font-weight:700;letter-spacing:-0.035em;line-height:1;font-synthesis:none}
main.pg .works-h1 .n50{font-family:var(--serif);color:var(--accent-strong)}
main.pg .works-h1 .works-t{font-family:var(--serif);font-size:clamp(34px,4.4vw,56px);line-height:1.04;color:var(--ink)}
main.pg .works-sub{color:var(--ink-2);font-size:17px;line-height:1.6}
main.pg .cat-chip{height:42px;padding:0 8px 0 16px;border-radius:999px;background:#fff;border:0;box-shadow:0 0 0 1px var(--line);font-size:14.5px;font-weight:500;color:var(--ink-2);
  transition:color var(--duration-quick) ease,box-shadow var(--duration-quick) ease}
main.pg .cat-chip:hover{color:var(--ink);box-shadow:0 0 0 1.5px var(--ink)}
main.pg .cat-chip i{background:var(--accent-soft);color:var(--accent-ink);border-radius:999px;font-style:normal;font-weight:600}
main.pg .works-cat h2{font-size:clamp(22px,2.2vw,28px)}
main.pg .work{border-radius:24px;background:#fff;box-shadow:none;transition:transform var(--duration-fast) var(--ease)}
main.pg .work:hover{transform:translateY(-3px);box-shadow:none}
main.pg .work-img{border-radius:20px;overflow:hidden;background:#f4efe8;box-shadow:0 0 0 1px rgba(17,17,17,.07)}
main.pg .work:hover .work-img{box-shadow:0 0 0 1px rgba(17,17,17,.08),0 24px 44px -28px rgba(90,55,25,.45)}
main.pg .work-name{font-weight:600;font-size:16.5px;letter-spacing:-0.02em;color:var(--ink)}
main.pg .work-tag{color:var(--ink-3);font-size:14px}
main.pg .work-prem{background:rgba(255,255,255,.92);color:var(--ink);border-radius:999px;font-weight:600;box-shadow:0 4px 14px -6px rgba(17,17,17,.3)}
main.pg .work-real{background:#e9f6ee;color:#1f7a45;border-radius:999px;font-weight:600}
main.pg .work-real::before{background:#22a35a}

/* ── atvejų studijos ── */
main.pg .case-study{border-color:var(--line)}
main.pg .cs-shot{border-radius:24px;box-shadow:var(--sh-shot);background:#f4efe8}
main.pg .cs-num{color:var(--accent-ink);font-weight:600}
main.pg .cs-tags .chip-mini{margin:0 6px 6px 0}
main.pg .cs-open{border-radius:999px;font-weight:600}
main.pg .cs-row{border-color:var(--line)}
main.pg .cs-label{color:var(--ink-3);font-weight:600}
main.pg .cs-score{background:#faf8f4;border:1px solid rgba(17,17,17,.07);border-radius:20px;box-shadow:none}
main.pg .cs-score .n{color:var(--ink);font-weight:600}
main.pg .honest{padding:44px 40px}

/* ── analizė ── */
main.pg .an-form{background:#fff;border-radius:32px;box-shadow:0 0 0 1px rgba(17,17,17,.06),0 34px 50px -34px rgba(130,80,40,.4);border:0}
main.pg .an-row input{border-radius:999px;background:#fff;border:0;box-shadow:0 0 0 1px var(--line-2);font-size:16px}
main.pg .an-row input:focus{box-shadow:0 0 0 2px var(--accent-strong);outline:0}
main.pg .an-bar i{background:var(--grad)}
main.pg .results{background:#fff}

/* ── privatumo politika ── */
main.pg .doc{padding-top:150px;background:linear-gradient(180deg,#fde8d7 0,#fff6ee 280px,#fff 560px)}
main.pg .doc-sec h2{font-size:clamp(22px,2.3vw,27px)}
main.pg .doc-sec a:not(.btn),main.pg .toc-card a{text-decoration-color:var(--accent-strong)}

/* ── blogas ── */
main.pg .post{padding-top:150px;background:linear-gradient(180deg,#fde8d7 0,#fff6ee 300px,#fff 620px)}
main.pg .post-back{color:var(--ink-3)}
main.pg .prose{color:var(--ink-body)}
main.pg .prose h2{font-size:clamp(24px,2.6vw,30px);letter-spacing:-0.03em}
main.pg .prose a{text-decoration-color:var(--accent-strong)}
main.pg .tldr li::before{background:var(--accent-strong)}
main.pg .posts{gap:16px}
main.pg .post-card{background:#faf8f4;border:1px solid rgba(17,17,17,.07);border-radius:24px;box-shadow:none;padding:30px 28px}
main.pg .post-card:hover{transform:translateY(-3px);box-shadow:0 18px 36px -24px rgba(90,55,25,.35)}
main.pg .post-card h2{font-size:21px;letter-spacing:-0.025em}
main.pg .pc-go{color:var(--accent-ink)}
main.pg .more a{font-weight:600}

/* ── mobilus ── */
@media(max-width:900px){
  main.pg .h-note{text-align:left}
  main.pg .faq-grid{grid-template-columns:1fr;gap:28px}
}
@media(max-width:860px){
  main.pg :is(.page-hero,.works-hero,.cs-hero,.an-hero,.blog-hero){padding:118px 0 64px}
  main.pg .doc,main.pg .post{padding-top:118px}
  main.pg .sec{padding:76px 0}
  main.pg .sec-head{flex-direction:column;align-items:flex-start;gap:14px}
}
@media(max-width:560px){
  main.pg :is(.page-hero,.cs-hero,.an-hero,.blog-hero) h1{font-size:clamp(36px,10.4vw,46px)}
  main.pg :is(.page-hero,.cs-hero,.an-hero,.blog-hero) .lead{font-size:17px}
  main.pg :is(.price-card,.pay-card,.spec-card,.cs-list){border-radius:26px;padding-left:22px;padding-right:22px}
  main.pg :is(.your-site,.post-end,.res-cta,.proof-solo){border-radius:28px;padding:36px 22px}
  main.pg .chip-pill{height:auto;min-height:36px;padding:7px 14px;font-size:13px;line-height:1.35;text-align:left}
}
"""
SKIN += r"""
/* buvę tamsūs paviršiai -> tamsus tekstas ant šviesaus */
main.pg :is(.honest,.doc-contact,.cs-list) :is(h2,h3,p,a,span,.lab,.last){color:var(--ink)}
main.pg :is(.honest,.doc-contact) p,main.pg .cs-list-note,main.pg .doc-contact .lab{color:var(--ink-2)}
main.pg .honest .last{color:var(--ink);font-weight:600}
main.pg .cs-list-row .k,main.pg .cs-list-note{color:var(--ink-3)}
main.pg .doc-contact{padding:26px 28px}
main.pg .cs-open{background:var(--ink);color:#fff}
main.pg .cs-open:hover{background:#2a2a2a}
main.pg .pcard-top{flex-wrap:wrap;gap:8px 12px}
main.pg .pcard-top .chip-mini{white-space:normal;max-width:100%}
"""
SKIN += r"""
main.pg .dom::first-letter,main.pg .dom *::first-letter{text-transform:none!important}
"""
SKIN += r"""
/* „Taip pat žiūrėkite“ juosta (kryžminės nuorodos, 2026-10-25) */
main.pg .rel-sec{padding:72px 0 0}
main.pg .rel{display:flex;flex-wrap:wrap;align-items:center;gap:12px 16px;padding:22px 26px;border-radius:24px;background:#faf8f4;box-shadow:0 0 0 1px rgba(17,17,17,.06)}
main.pg .rel-t{font-size:14px;font-weight:600;color:var(--ink-3);margin-right:4px}
main.pg .rel-l{display:flex;flex-wrap:wrap;gap:8px}
main.pg .rel-l a{display:inline-flex;align-items:center;min-height:40px;padding:0 16px;border-radius:999px;background:#fff;color:var(--ink);font-size:14.5px;font-weight:500;
  text-decoration:none;box-shadow:0 0 0 1px var(--line);transition:box-shadow var(--duration-quick) ease,transform var(--duration-fast) var(--ease)}
main.pg .rel-l a:hover{box-shadow:0 0 0 1.5px var(--ink);transform:translateY(-1px)}
main.pg .pc-range .pc-from-in{font-size:21px;font-weight:500;letter-spacing:-0.02em;margin-right:6px}
@media(max-width:560px){main.pg .rel{padding:20px 18px}main.pg .rel-l a{min-height:44px}main.pg .price-strip{border-radius:24px}}
"""
