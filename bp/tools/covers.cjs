// Cover photos (1080x1920 JPG) for the 3 BP parts, rendered in Chromium with the house fonts.
//   bash tools/covers.sh            (extracts the background frames, then runs this)
//   node tools/covers.cjs <bg_dir> <out_dir>
// Key text sits inside y 300..1600 so the TikTok/IG profile grid (3:4 centre crop) still shows it.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const [, , BG, OUT] = process.argv;
const A = path.resolve(__dirname, '../assets');
const url = (f, mime) => `data:${mime};base64,` + fs.readFileSync(f).toString('base64');
const font = f => url(path.join(A, 'fonts', f), 'font/woff2');
const img = f => url(path.join(A, 'img', f), 'image/jpeg');
const bg = n => url(path.join(BG, `bg${n}.jpg`), 'image/jpeg');

const css = `
@font-face{font-family:Archivo;src:url(${font('archivo-black.woff2')})}
@font-face{font-family:Montserrat;src:url(${font('montserrat.woff2')});font-weight:100 900}
html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}
.bg{position:absolute;inset:0;background-size:cover;background-position:center;filter:saturate(1.12) contrast(1.06)}
.shade{position:absolute;inset:0}
.c{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;text-align:center}
.part{font-family:Archivo;font-size:44px;color:#12131A;background:#FFC928;padding:10px 30px 12px;border-radius:999px;
      letter-spacing:.06em;box-shadow:0 8px 30px rgba(0,0,0,.45)}
.series{font-family:Montserrat;font-weight:800;font-size:30px;letter-spacing:.24em;color:#fff;text-shadow:0 3px 12px rgba(0,0,0,.8)}
.chrome{font-family:Archivo;line-height:.98;text-transform:uppercase;
        background:linear-gradient(180deg,#fff 0%,#fff 38%,#c9ced8 52%,#f4f6fa 70%,#aab1bd 100%);
        -webkit-background-clip:text;background-clip:text;color:transparent;
        filter:drop-shadow(0 0 2px rgba(0,0,0,.9)) drop-shadow(0 8px 26px rgba(0,0,0,.75)) drop-shadow(0 0 30px var(--glow,rgba(60,140,255,.55)))}
.y{font-family:Archivo;color:#FFC928;text-shadow:0 0 2px #000,0 8px 30px rgba(0,0,0,.8),0 0 40px rgba(255,201,40,.45)}
.r{font-family:Archivo;color:#FF3B3B;text-shadow:0 0 2px #000,0 8px 30px rgba(0,0,0,.8),0 0 44px rgba(255,59,59,.6)}
.box{font-family:Montserrat;font-weight:900;font-size:46px;color:#12131A;background:#fff;padding:12px 28px 14px;
     transform:rotate(-2deg);box-shadow:0 10px 30px rgba(0,0,0,.45);white-space:nowrap}
.box b{color:#E5383B}
.tag{display:inline-flex;align-items:center;gap:14px;font-family:Montserrat;font-weight:900;font-style:italic;font-size:38px;color:#12131A;
     background:#fff;padding:8px 26px 8px 8px;border-radius:999px;box-shadow:0 10px 30px rgba(0,0,0,.45);white-space:nowrap}
.tag i{width:58px;height:58px;border-radius:50%;background:#12131A;color:#fff;font-style:normal;display:flex;align-items:center;
       justify-content:center;font-size:32px}
.card{position:absolute;border-radius:34px;overflow:hidden;border:8px solid #fff;box-shadow:0 20px 60px rgba(0,0,0,.6)}
.card img{display:block;width:100%;height:100%;object-fit:cover}
.read{font-family:Archivo;font-size:64px;line-height:1;color:#fff;padding:18px 26px 16px;border-radius:26px;
      background:rgba(12,18,38,.86);border:5px solid var(--b);box-shadow:0 0 34px var(--b),0 14px 40px rgba(0,0,0,.5)}
.read small{display:block;font-family:Montserrat;font-weight:800;font-size:26px;letter-spacing:.14em;color:var(--b);margin-bottom:8px}
.arrow{font-family:Archivo;font-size:84px;color:#fff;text-shadow:0 6px 20px rgba(0,0,0,.8)}
.row{display:flex;align-items:center;gap:22px}
.handle{font-family:Montserrat;font-weight:800;font-size:32px;color:#fff;background:rgba(0,0,0,.5);padding:10px 26px;border-radius:999px;
        border:2px solid rgba(255,255,255,.35)}`;

const top = `linear-gradient(180deg,rgba(0,0,0,.62) 0%,rgba(0,0,0,0) 24%)`;
const bottom = s => `linear-gradient(0deg,rgba(0,0,0,.88) 0%,rgba(0,0,0,.55) ${s}%,rgba(0,0,0,0) ${s + 22}%)`;
const base = (n, shade, pos = 'center') =>
  `<div class="bg" style="background-image:url(${bg(n)});background-position:${pos}"></div>
   <div class="shade" style="background:${shade}"></div>`;
const head = n => `<div class="c part" style="top:150px">PART ${n} / 3</div>
   <div class="c series" style="top:232px">SIRI TEKANAN DARAH</div>`;

const covers = {
  // Part 1: the question + the answer number.
  'BP_Part1_Cover.jpg': base(1, `${top},${bottom(30)}`) + head(1) + `
    <div class="c box" style="top:930px">JANGAN TERUS <b>CHECK!</b> &#9995;</div>
    <div class="c chrome" style="top:1050px;font-size:96px">KENAPA KENA<br>REHAT</div>
    <div class="c y" style="top:1250px;font-size:196px;line-height:1">5-10</div>
    <div class="c chrome" style="top:1450px;font-size:76px">MINIT DULU?</div>
    <div class="c handle" style="top:1700px">@khalidkacak</div>`,
  // Part 2: the experiment (stairs x10) + the open question.
  'BP_Part2_Cover.jpg': base(2, `${top},${bottom(34)}`) + head(2) + `
    <div class="c tag" style="top:900px"><i>&#127939;</i>EKSPERIMEN</div>
    <div class="c chrome" style="top:1010px;font-size:104px;--glow:rgba(255,80,80,.5)">NAIK TURUN<br>TANGGA</div>
    <div class="c y" style="top:1210px;font-size:210px;line-height:1">10X!</div>
    <div class="c row" style="top:1450px">
      <div class="read" style="--b:#3DDC84"><small>SEBELUM</small>135/84</div>
      <div class="arrow">&#10140;</div>
      <div class="read" style="--b:#FF3B3B"><small>SELEPAS</small>???</div>
    </div>
    <div class="c handle" style="top:1700px">@khalidkacak</div>`,
  // Part 3: the shock number on top, face + monitor in the middle, the lesson at the bottom.
  'BP_Part3_Cover.jpg': base(3, `${top},linear-gradient(180deg,rgba(0,0,0,.55) 0%,rgba(0,0,0,0) 34%),${bottom(26)}`, '50% 62%') + head(3) + `
    <div class="c chrome" style="top:330px;font-size:70px;--glow:rgba(255,60,60,.55)">LEPAS NAIK TANGGA&hellip;</div>
    <div class="c r" style="top:420px;font-size:200px;line-height:1">164/92?!</div>
    <div class="card" style="left:60px;top:640px;width:300px;height:311px;transform:rotate(-5deg)"><img src="${img('bp_164.jpg')}"></div>
    <div class="c row" style="top:1290px">
      <div class="read" style="--b:#3DDC84"><small>RELAX</small>135/84</div>
      <div class="arrow">VS</div>
      <div class="read" style="--b:#FF3B3B"><small>LEPAS TANGGA</small>164/92</div>
    </div>
    <div class="c box" style="top:1500px">KEPUTUSAN <b>MENGEJUTKAN!</b></div>
    <div class="c handle" style="top:1700px">@khalidkacak</div>`,
};

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [f, body] of Object.entries(covers)) {
    await p.setContent(`<html><head><style>${css}</style></head><body>${body}</body></html>`);
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(OUT, f), type: 'jpeg', quality: 92 });
    console.log(path.join(OUT, f));
  }
  await b.close();
})();
