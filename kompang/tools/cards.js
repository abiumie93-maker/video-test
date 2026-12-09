// Transparent 1080x1920 PNG overlays for the kompang clips (house fonts via woff2, rendered in Chromium).
//   node tools/cards.js <out_dir> <title> <subtitle>
// -> title.png (top: group name + song title) and follow.png (end: follow card)
const { chromium } = require('playwright');
const path = require('path');
const [, , out, title, sub] = process.argv;
const fs = require('fs');
const FD = path.resolve(__dirname, '../assets/fonts');
const font = f => 'data:font/woff2;base64,' + fs.readFileSync(path.join(FD, f)).toString('base64');
const HANDLE = '@kompang5beradik_official';
const css = `
@font-face{font-family:Archivo;src:url(${font('archivo-black.woff2')})}
@font-face{font-family:Montserrat;src:url(${font('montserrat.woff2')});font-weight:100 900}
html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}
.c{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;text-align:center}
.grp{top:150px;font-family:Montserrat;font-weight:800;font-size:40px;letter-spacing:.22em;color:#FFC928;
     text-shadow:0 3px 14px rgba(0,0,0,.7)}
.tt{top:212px;max-width:960px;font-family:Archivo;font-size:84px;line-height:1.02;color:#fff;text-transform:uppercase;
    text-shadow:0 6px 24px rgba(0,0,0,.75),0 0 2px #000}
.sub{top:auto;bottom:300px;font-family:Montserrat;font-weight:700;font-size:38px;color:#fff;padding:12px 26px;border-radius:999px;
     background:rgba(0,0,0,.45);backdrop-filter:blur(6px)}
.fl{top:1440px;display:flex;align-items:center;gap:16px;padding:16px 18px 16px 16px;border-radius:999px;background:rgba(15,15,18,.78);
    border:3px solid rgba(255,255,255,.4);box-shadow:0 16px 40px rgba(0,0,0,.5)}
.av{width:96px;height:96px;border-radius:50%;background:linear-gradient(135deg,#25F4EE,#FE2C55);display:flex;align-items:center;
    justify-content:center;font-family:Archivo;font-size:44px;color:#fff;border:4px solid #fff}
.nm{font-family:Montserrat;font-weight:800;font-size:35px;white-space:nowrap;color:#fff;text-align:left}
.nm small{display:block;font-weight:700;font-size:26px;color:#FFC928;letter-spacing:.08em}
.bt{padding:14px 24px 16px;border-radius:18px;background:#FE2C55;color:#fff;font-family:Archivo;font-size:36px;white-space:nowrap}
.big{top:1300px;font-family:Archivo;font-size:84px;color:#fff;text-shadow:0 6px 24px rgba(0,0,0,.8)}
.big b{color:#FFC928;font-weight:400}`;
const pages = {
  'title.png': `<div class="c grp">KOMPANG 5 BERADIK</div><div class="c tt">${title}</div>` + (sub ? `<div class="c sub">${sub}</div>` : ''),
  'follow.png': `<div class="c big">JOM <b>FOLLOW!</b></div>
     <div class="c fl"><div class="av">K5</div><div class="nm"><small>KOMPANG 5 BERADIK</small>${HANDLE}</div><div class="bt">+ FOLLOW</div></div>`,
};
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [f, body] of Object.entries(pages)) {
    await p.setContent(`<html><head><style>${css}</style></head><body>${body}</body></html>`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(out, f), omitBackground: true });
  }
  await b.close();
})();
