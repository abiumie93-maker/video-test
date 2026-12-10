// Cover photo (1080x1920 JPG) for the EPFR operation video, rendered in Chromium with the house fonts.
//   bash tools/covers.sh   (or: node tools/covers.cjs <frames_dir> <out_dir>)
// Key text sits in y 300..1600 (title block in the middle, y 800..1170; the selfie is lifted 500px so the face sits above it).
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
.bgb{position:absolute;inset:-40px;background:url(${fr('bg.jpg')}) center/cover;filter:blur(30px) brightness(.55)}
.bg{position:absolute;left:0;top:-500px;width:1080px;height:1920px;background:url(${fr('bg.jpg')}) center/cover;-webkit-mask-image:linear-gradient(180deg,#000 80%,transparent 98%);mask-image:linear-gradient(180deg,#000 80%,transparent 98%);filter:saturate(1.1) contrast(1.05) brightness(1.04)}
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
.chip i{font-style:normal;width:52px;height:52px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;font-size:30px}
.pol{position:absolute;width:250px;height:310px;border:9px solid #fff;border-radius:22px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.6)}
.pol img{width:100%;height:100%;object-fit:cover}
.pol span{position:absolute;left:0;right:0;bottom:0;padding:8px 0 10px;text-align:center;font-family:Archivo;font-size:28px;color:#fff;
          background:linear-gradient(0deg,rgba(0,0,0,.8),rgba(0,0,0,0))}
.handle{font-family:Montserrat;font-weight:800;font-size:32px;color:#fff;background:rgba(0,0,0,.5);padding:10px 26px;border-radius:999px;
        border:2px solid rgba(255,255,255,.35)}`;

const body = `<div class="bgb"></div><div class="bg"></div><div class="shade"></div>
  <div class="c pill" style="top:800px">PENGALAMAN OPERASI KAKI</div>
  <div class="c chrome" style="top:900px;font-size:104px;white-space:nowrap">CUCUK EPIDURAL</div>
  <div class="c y" style="top:1018px;font-size:136px;white-space:nowrap">RASA APA?!</div>
  <div class="pol" style="left:46px;top:1215px;transform:rotate(-7deg)"><img src="${fr('ot.jpg')}"><span>OT DAY</span></div>
  <div class="pol" style="left:415px;top:1240px;transform:rotate(2deg)"><img src="${fr('epi.jpg')}"><span>EPIDURAL</span></div>
  <div class="pol" style="right:46px;top:1215px;transform:rotate(7deg)"><img src="${fr('bed.jpg')}"><span>LEPAS OPERATE</span></div>
  <div class="c box" style="top:1580px;font-size:40px">EPFR + <b>CALCANEAL SPUR EXCISION</b></div>
  <div class="c chips" style="top:1680px">
    <div class="chip"><i>&#127973;</i>KPJ SEREMBAN</div><div class="chip"><i>&#127857;</i>TERUS BOLEH MAKAN</div>
  </div>
  <div class="c handle" style="top:1790px;font-size:28px;padding:6px 22px">@khalidkacak</div>`;

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(`<html><head><style>${css}</style></head><body>${body}</body></html>`);
  await p.evaluate(() => document.fonts.ready);
  const f = path.join(OUT, 'EPFR_Cover.jpg');
  await p.screenshot({ path: f, type: 'jpeg', quality: 92 });
  console.log(f);
  await b.close();
})();
