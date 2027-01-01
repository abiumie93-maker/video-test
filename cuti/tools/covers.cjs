// Covers for the Monkeys Canopy holiday vlog: 1080x1920 (Reels vlog + highlight) and a 1920x1080 YouTube thumbnail, rendered in Chromium with the house fonts.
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


// [name, bg, pill, chrome, chromePx, yellow, yellowPx, polaroids [[img,label,pos]x3], box html, chips [[icon,text]]]
// bg = landscape frame of the family dinner time-lapse: 1080x770 band at the top (all three faces y~130-470, food ~560), title below.
const C = [
  ['MONKEYS_CANOPY_Vlog_NewYear_Reels', 'tl', 'VLOG CUTI KELUARGA', 'MONKEYS CANOPY', 100, 'SAMBUT NEW YEAR 2027', 70,
    [['fw', 'BUNGA API', 'center 40%'], ['pool', 'KOLAM INFINITY', 'center 50%'], ['dino', 'DINO WALK', 'center 50%']],
    'Tip: <b>15%</b> aktiviti &middot; <b>10%</b> A\'HAN', [['&#10003;', 'CAFE ATAS AIR'], ['&#10003;', 'NEW YEAR 2027']]],
  ['MONKEYS_CANOPY_Highlight_1m30', 'tl', 'HIGHLIGHT 1:30', 'CUTI NEW YEAR', 104, 'MONKEYS CANOPY RESORT', 66,
    [['climb', 'PANJAT', 'center 40%'], ['fw', 'BUNGA API', 'center 40%'], ['aerial', 'RESORT', 'center 50%']],
    'Semua moment <b>terbaik</b>', [['&#10003;', 'FAMILY TRIP'], ['&#10003;', 'NEW YEAR 2027']]],
];
const body = ([, bg, pill, chrome, cpx, yel, ypx, pols, box, chips]) => `
  <div class="bgb" style="background-image:url(${fr(bg + '.jpg')})"></div>
  <div class="bg" style="top:50px;height:770px;background-size:cover;background-position:60% 0;-webkit-mask-image:linear-gradient(180deg,#000 82%,transparent 100%);mask-image:linear-gradient(180deg,#000 82%,transparent 100%);background-image:url(${fr(bg + '.jpg')})"></div><div class="shade"></div>
  <div class="c" style="top:80px;font-family:Montserrat;font-weight:800;font-size:30px;color:#fff;background:rgba(0,0,0,.45);padding:8px 22px;border-radius:999px">&#9679; time-lapse makan malam kat A'HAN THAI</div>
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
    const f = path.join(OUT, `${c[0]}_Cover.jpg`);
    await p.screenshot({ path: f, type: 'jpeg', quality: 92 });
    console.log(f);
  }
  // YouTube thumbnail 1920x1080: the dinner time-lapse frame full bleed (faces top half), title over the dark table below
  await p.setViewportSize({ width: 1920, height: 1080 });
  const yt = `<html><head><style>${css}
    html,body{width:1920px;height:1080px}
    .ybg{position:absolute;left:0;top:-90px;width:1920px;height:1170px;background:url(${fr('tl.jpg')}) center/cover;filter:saturate(1.12) contrast(1.05) brightness(1.05)}
    .ysh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 50%,rgba(0,0,0,.6) 66%,rgba(0,0,0,.85) 100%)}
  </style></head><body>
    <div class="ybg"></div><div class="ysh"></div>
    <div class="c pill" style="top:660px;font-size:40px">VLOG CUTI KELUARGA</div>
    <div class="c chrome" style="top:745px;font-size:112px;white-space:nowrap">MONKEYS CANOPY</div>
    <div class="c y" style="top:875px;font-size:72px;white-space:nowrap">SAMBUT NEW YEAR 2027</div>
    ${[['drone','RESORT','left:50px;top:735px;transform:rotate(-6deg)'],['fw','BUNGA API','right:50px;top:735px;transform:rotate(6deg)']].map(([im,lb,st])=>`<div class="pol" style="${st};width:215px;height:245px"><img src="${fr(im+'.jpg')}"><span>${lb}</span></div>`).join('')}
    <div class="handle" style="position:absolute;left:0;right:0;margin:0 auto;width:fit-content;bottom:22px;font-size:28px;padding:6px 22px">@khalidkacak</div>
  </body></html>`;
  await p.setContent(yt);
  await p.evaluate(() => document.fonts.ready);
  const fy = path.join(OUT, 'MONKEYS_CANOPY_Vlog_NewYear_YouTube_Thumbnail.jpg');
  await p.screenshot({ path: fy, type: 'jpeg', quality: 92 });
  console.log(fy);
  await b.close();
})();
