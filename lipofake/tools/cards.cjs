// Full-frame 1080x1920 picture cards for the Lipo-C ORI vs FAKE video: node tools/cards.cjs
// photo cards (the user's ORI/FAKE photos on a blurred backdrop) + proof cards (email / harga & tarikh luput, ORI vs FAKE).
// Top third (y < 520) is kept free for the TOUR titles.
const { chromium } = require('playwright');
const path = require('path');
const ROOT = path.join(__dirname, '..');
const A = (p) => 'file://' + path.join(ROOT, 'assets', p);
const font = (n, f) => `@font-face{font-family:'${n}';src:url(${A('fonts/' + f)})}`;
const CSS = `${font('Mont', 'montserrat.woff2')}${font('Caveat', 'caveat-700.woff2')}
*{margin:0;padding:0;box-sizing:border-box} body{width:1080px;height:1920px;overflow:hidden;background:#111;font-family:Mont}
.bg{position:absolute;inset:-60px;background-size:cover;background-position:center;filter:blur(40px) brightness(.45)}
.ph{position:absolute;left:40px;right:40px;top:470px;height:1333px;border-radius:34px;background-size:cover;background-position:center;
  box-shadow:0 30px 80px rgba(0,0,0,.6);border:6px solid #fff}
.pan{position:absolute;left:60px;right:60px;background:#fff;border-radius:30px;padding:34px 30px 30px;box-shadow:0 24px 70px rgba(0,0,0,.55)}
.pill{position:absolute;top:-30px;left:34px;padding:8px 30px;border-radius:40px;font-weight:800;font-size:40px;color:#fff;letter-spacing:2px}
.o{background:#22B35E}.f{background:#E5484D}
.crop{width:100%;border-radius:16px;display:block}
.two{display:flex;gap:18px;align-items:center}.two img{flex:1;min-width:0;border-radius:16px}
.note{margin-top:18px;font-weight:800;font-size:44px;color:#12131A;text-align:center}
.note b{color:#E5484D}.note i{font-style:normal;color:#22B35E}
`;
const photo = (img) => `<div class="bg" style="background-image:url(${A(img)})"></div><div class="ph" style="background-image:url(${A(img)})"></div>`;
const proof = (bg, o, f, no, nf, extra = '') => `<div class="bg" style="background-image:url(${A(bg)})"></div>
  <div class="pan" style="top:560px"><div class="pill o">ORI</div>${o}<div class="note">${no}</div></div>
  <div class="pan" style="top:1110px"><div class="pill f">FAKE</div>${f}<div class="note">${nf}</div></div>${extra}`;
const C = [
  ['c_front', photo('img/src/p000612.jpg')],
  ['c_back', photo('img/src/p000626.jpg')],
  ['c_open', photo('img/src/p000634.jpg')],
  ['c_sachet', photo('img/src/p000714.jpg')],
  ['c_sachet2', photo('img/src/p000721.jpg')],
  ['c_side', photo('img/src/p003541.jpg')],
  ['c_email', proof('img/src/p000626.jpg', `<img class="crop" src="${A('img/src/email_o.jpg')}">`,
    `<img class="crop" src="${A('img/src/email_f.jpg')}">`, '@gmail<i>.</i>com &#10003;', '@pgmail com <b>&#10007; tiada titik</b>')],
  ['c_harga', proof('img/src/p000626.jpg',
    `<div class="two"><img src="${A('img/src/price_o.jpg')}"><img src="${A('img/src/exp_o.jpg')}"></div>`,
    `<div class="two"><img src="${A('img/src/price_f.jpg')}"><img src="${A('img/src/exp_f.jpg')}"></div>`,
    'RM99 &middot; luput OCTO 2028', '<b>RM89</b> &middot; murah RM10')],
];
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [n, html] of C) {
    const tmp = path.join(ROOT, 'assets', '_card.html');
    require('fs').writeFileSync(tmp, `<html><head><style>${CSS}</style></head><body>${html}</body></html>`);
    await p.goto('file://' + tmp);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(150);
    const f = path.join(ROOT, 'assets', 'img', n + '.jpg');
    await p.screenshot({ path: f, type: 'jpeg', quality: 90 });
    console.log(f);
  }
  require('fs').unlinkSync(path.join(ROOT, 'assets', '_card.html'));
  await b.close();
})();
