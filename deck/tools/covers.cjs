// Cover photos (1080x1920 JPG) for the 4 outdoor floor deck videos, rendered in Chromium with the house fonts.
//   bash tools/covers.sh
// Key text sits in y 300..1600 (title block in the middle, y 800..1170; bg lifted per cover so the face sits above it).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const [, , FR, OUT] = process.argv;
const A = path.resolve(__dirname, '../assets');
const url = (f, mime) => `data:${mime};base64,` + fs.readFileSync(f).toString('base64');
const font = f => url(path.join(A, 'fonts', f), 'font/woff2');
const fr = f => url(path.join(FR, f), 'image/jpeg');

const css = `
@font-face{font-family:Archivo;src:url(${font('archivo-black.woff2')})}
@font-face{font-family:Montserrat;src:url(${font('montserrat.woff2')});font-weight:100 900}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}
.bgb{position:absolute;inset:-40px;background-position:center;background-size:cover;filter:blur(30px) brightness(.55)}
.bg{position:absolute;left:0;width:1080px;height:1920px;background-position:center;background-size:cover;-webkit-mask-image:linear-gradient(180deg,#000 80%,transparent 98%);mask-image:linear-gradient(180deg,#000 80%,transparent 98%);filter:saturate(1.1) contrast(1.05) brightness(1.04)}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 36%,rgba(0,0,0,.55) 44%,rgba(0,0,0,.7) 60%,rgba(0,0,0,.8) 100%)}
.c{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;text-align:center}
.pill{font-family:Archivo;font-size:44px;color:#12131A;background:#FFC928;padding:10px 32px 12px;border-radius:999px;
      letter-spacing:.05em;box-shadow:0 8px 30px rgba(0,0,0,.45)}
.chrome{font-family:Archivo;line-height:.98;text-transform:uppercase;
        background:linear-gradient(180deg,#fff 0%,#fff 38%,#c9ced8 52%,#f4f6fa 70%,#aab1bd 100%);
        -webkit-background-clip:text;background-clip:text;color:transparent;
        filter:drop-shadow(0 0 2px rgba(0,0,0,.9)) drop-shadow(0 8px 26px rgba(0,0,0,.75)) drop-shadow(0 0 30px rgba(80,160,255,.6))}
.y{font-family:Archivo;color:#FFC928;line-height:1;text-shadow:0 0 2px #000,0 8px 30px rgba(0,0,0,.8),0 0 40px rgba(255,201,40,.45)}
.box{font-family:Montserrat;font-weight:900;font-size:50px;color:#12131A;background:#fff;padding:12px 30px 14px;
     transform:rotate(-2deg);box-shadow:0 10px 30px rgba(0,0,0,.45);white-space:nowrap}
.box b{color:#E5383B}
.chips{display:flex;gap:16px}
.chip{display:flex;align-items:center;gap:10px;font-family:Montserrat;font-weight:900;font-size:32px;color:#fff;padding:12px 22px 12px 14px;
      border-radius:999px;background:rgba(15,15,18,.72);border:3px solid rgba(255,255,255,.45);box-shadow:0 10px 26px rgba(0,0,0,.45);white-space:nowrap}
.chip i{font-style:normal;color:#14a44d;font-weight:900;width:52px;height:52px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;font-size:30px}
.pol{position:absolute;width:250px;height:310px;border:9px solid #fff;border-radius:22px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.6)}
.pol img{width:100%;height:100%;object-fit:cover}
.pol span{position:absolute;left:0;right:0;bottom:0;padding:8px 0 10px;text-align:center;font-family:Archivo;font-size:28px;color:#fff;
          background:linear-gradient(0deg,rgba(0,0,0,.8),rgba(0,0,0,0))}
.handle{font-family:Montserrat;font-weight:800;font-size:32px;color:#fff;background:rgba(0,0,0,.5);padding:10px 26px;border-radius:999px;
        border:2px solid rgba(255,255,255,.35)}`;


// [name, bg, lift, pill, chrome, chromePx, yellow, yellowPx, polaroids [[img,label]x3], box html, chips [[icon,text]]]
const C = [
  ['1_120Keping', 'f1', 200, 'OUTDOOR FLOOR DECK', 'SAYA PAKAI', 118, '120 KEPING!', 132,
    [['count', 'KIRA SAMA-SAMA', 'center 40%'], ['chairs', 'LUAR RUMAH', 'center 60%'], ['lepak', 'LEPAK', 'center 45%']],
    'Berapa keping <b>untuk porch?</b>', [['&#10003;', '30&times;30 CM'], ['&#10003;', 'PASANG SENDIRI']]],
  ['2_TransformasiPorch', 'f2', 170, 'OUTDOOR FLOOR DECK', 'RUMAH AUTO', 116, 'NAMPAK CANTIK!', 104,
    [['night', 'MALAM TU', 'center 50%'], ['install', 'PETAK DEMI PETAK', 'center 60%'], ['done', 'SIAP!', 'center 60%']],
    'Pasang sendiri <b>malam-malam</b>', [['&#10003;', 'WARNA COFFEE'], ['&#10003;', 'HIAS POKOK']]],
  ['3_HujanSenangBasuh', 'f3', 200, 'OUTDOOR FLOOR DECK', 'KENA HUJAN?', 116, 'TAK ADA MASALAH!', 90,
    [['rain', 'TENGAH HUJAN', 'center 50%'], ['mop', 'MOP JE', 'center 45%'], ['shine', 'BERKILAT', 'center 50%']],
    'Kotor? <b>Basuh je!</b>', [['&#10003;', 'BOLEH BASUH'], ['&#10003;', 'KAKI AYAM']]],
  ['4_PenutupHujung', 'f4', 190, 'EDGE TRIM COFFEE', 'HUJUNG DECK', 116, 'TAK CANTIK?', 128,
    [['edge', 'GIGI-GIGI', 'center 60%'], ['trims', 'PENUTUP', 'center 50%'], ['corner', 'BUCU', 'center 50%']],
    'Tutup guna <b>penutup ni!</b>', [['&#10003;', 'KEMAS'], ['&#10003;', 'PREMIUM']]],
];

const body = ([, bg, lift, pill, chrome, cpx, yel, ypx, pols, box, chips]) => `
  <div class="bgb" style="background-image:url(${fr(bg + '.jpg')})"></div>
  <div class="bg" style="top:${-lift}px;background-image:url(${fr(bg + '.jpg')})"></div><div class="shade"></div>
  <div class="c pill" style="top:${895 - cpx}px">${pill}</div>
  <div class="c chrome" style="top:${1000 - cpx}px;font-size:${cpx}px;white-space:nowrap">${chrome}</div>
  <div class="c y" style="top:1018px;font-size:${ypx}px;white-space:nowrap">${yel}</div>
  ${pols.map(([im, lb, pos], k) => `<div class="pol" style="${['left:46px;top:1235px;transform:rotate(-7deg)', 'left:415px;top:1260px;transform:rotate(2deg)', 'right:46px;top:1235px;transform:rotate(7deg)'][k]}"><img src="${fr(im + '.jpg')}" style="object-position:${pos || 'center'}"><span>${lb}</span></div>`).join('')}
  <div class="c box" style="top:1600px;font-size:46px">${box}</div>
  <div class="c chips" style="top:1700px">${chips.map(([i, t]) => `<div class="chip"><i>${i}</i>${t}</div>`).join('')}</div>
  <div class="c handle" style="top:1806px;font-size:28px;padding:6px 22px">@khalidkacak</div>`;

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const c of C) {
    await p.setContent(`<html><head><style>${css}</style></head><body>${body(c)}</body></html>`);
    await p.evaluate(() => document.fonts.ready);
    const f = path.join(OUT, `DECK_${c[0]}_Cover.jpg`);
    await p.screenshot({ path: f, type: 'jpeg', quality: 92 });
    console.log(f);
  }
  await b.close();
})();
