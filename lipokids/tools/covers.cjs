// Cover photos (1080x1920 JPG) for the 10 Lipo-Kids videos, rendered in Chromium with the house fonts.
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
.chip i{font-style:normal;width:52px;height:52px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;font-size:30px}
.pol{position:absolute;width:250px;height:310px;border:9px solid #fff;border-radius:22px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.6)}
.pol img{width:100%;height:100%;object-fit:cover}
.pol span{position:absolute;left:0;right:0;bottom:0;padding:8px 0 10px;text-align:center;font-family:Archivo;font-size:28px;color:#fff;
          background:linear-gradient(0deg,rgba(0,0,0,.8),rgba(0,0,0,0))}
.handle{font-family:Montserrat;font-weight:800;font-size:32px;color:#fff;background:rgba(0,0,0,.5);padding:10px 26px;border-radius:999px;
        border:2px solid rgba(255,255,255,.35)}`;


// [name, bg, lift, pill, chrome, chromePx, yellow, yellowPx, polaroids [[img,label]x3], box html, chips [[icon,text]]]
const C = [
  ['01_RM3Sehari', 't14a', 230, 'PARENTS, JUJUR...', 'BERAPA SEHARI', 100, 'RM3 JE?!', 150,
    [['box', 'LIPO-KIDS'], ['sachet', '1 SACHET'], ['k8', 'ANAK SUKA']], 'Rahsia <b>RM3</b> sehari untuk anak', [['&#127827;', 'RASA BUAH-BUAH'], ['&#128230;', '30 SACHET']]],
  ['02_PickyEater', 't11a', 200, 'ANAK SUSAH MAKAN?', 'PICKY EATER', 108, 'CUBA NI!', 150,
    [['k8', 'MAKAN SENDIRI'], ['sofia', 'MANIS!'], ['box', 'LIPO-KIDS']], 'Anak <b>memilih makanan</b>?', [['&#127855;', 'ADA HONEY'], ['&#127827;', 'MIX BERRIES']]],
  ['03_SedapKe', 'sofia', 140, 'UJI RASA DENGAN ANAK', 'SEDAP KE', 132, 'LIPO-KIDS?', 132,
    [['spoon', 'TEKSTUR'], ['k3', 'NAK LAGI'], ['box', 'LIPO-KIDS']], 'Jawapan <b>Sofia</b> buat aku senyum', [['&#127855;', 'ADA HONEY'], ['&#128523;', 'MANIS']]],
  ['04_3CaraMakan', 'spoon', 200, 'RAMAI TAK TAHU', '3 CARA MAKAN', 104, 'LIPO-KIDS', 140,
    [['sachet', '1) TERUS'], ['spoon2', '2) AIR MASAK'], ['box', '3) SEJUK BEKU']], 'Cara <b>no.3</b> anak paling suka', [['&#129348;', '1 SACHET 2 SUDU'], ['&#129482;', 'PETI AIS']]],
  ['05_ItsTime', 't10b', 330, 'RUTIN PETANG KAMI', "IT'S TIME FOR", 100, 'LIPO-KIDS!', 140,
    [['t11c', 'PIA'], ['sachet', 'SACHET'], ['box', 'RASA BUAH']], 'Anak-anak <b>tunggu</b> waktu ni', [['&#127968;', 'HOME ROUTINE'], ['&#127827;', 'RASA BUAH-BUAH']]],
  ['06_1Sachet2Sudu', 't14c', 200, 'JIMAT GILA', '1 SACHET', 140, '= 2 SUDU!', 140,
    [['sachet', 'SACHET'], ['sofia', 'MANIS'], ['box', '30 SACHET']], 'Kira-kira <b>RM3</b> sehari je', [['&#129348;', '2 SUDU'], ['&#127855;', 'ADA HONEY']]],
  ['07_MakanApaTu', 'k3', 260, 'TANGKAP BASAH!', 'MAKAN', 140, 'APA TU?!', 150,
    [['k8', 'DIA PUN SAMA'], ['sachet', 'SACHET NI'], ['box', 'LIPO-KIDS']], 'Anak aku <b>makan sendiri</b>', [['&#127827;', 'RASA BUAH-BUAH'], ['&#127855;', 'ADA HONEY']]],
  ['08_Investment', 't11b', 300, 'PADA SAYA, INI', 'INVESTMENT', 116, 'UNTUK ANAK', 130,
    [['t10a', 'PIA'], ['sofia', 'SOFIA'], ['box', 'LIPO-KIDS']], 'Bukan <b>membazir</b>, ini sebabnya', [['&#128106;', 'PARENTS'], ['&#128230;', '30 SACHET']]],
  ['09_ApaDalam', 't14b', 240, 'JOM TENGOK', 'APA ADA DALAM', 96, 'LIPO-KIDS?', 140,
    [['bahan5', 'BAHAN'], ['kotak', 'KOTAK'], ['sachet', 'SACHET']], '<b>Multivitamin</b> &amp; multimineral', [['&#127855;', 'HONEY'], ['&#127827;', 'MIX BERRIES']]],
  ['10_Tekstur', 'unbox', 150, 'REVIEW JUJUR', 'TEKSTUR & RASA', 92, 'MACAM NI!', 150,
    [['tek', 'SEDAP KE?'], ['spoon', 'TEKSTUR'], ['sofia', 'RASA']], 'Sebelum beli, <b>tengok ni dulu</b>', [['&#129348;', '1 SACHET 2 SUDU'], ['&#127855;', 'ADA HONEY']]],
  ['11_BacaLabel', 't14d', 150, 'PARENTS, PERNAH BACA?', 'LABEL BELAKANG', 100, 'LIPO-KIDS', 150,
    [['label_nutri', 'NUTRISI', '0% 50%'], ['label_ingr', 'BAHAN', '0% 50%'], ['mesti', 'MeSTI', '22% 0%']], '<b>24 nutrien</b> dalam Lipo-Kids', [['&#127818;', '250MG VITAMIN C'], ['&#128230;', '30 SACHET']]],
  ['12_Gula03g', 'k8b', 60, 'SUPPLEMENT ANAK', 'PENUH GULA?', 120, 'CUMA 0.3 G!', 150,
    [['label_nutri', 'LABEL', '0% 50%'], ['label_ingr', 'BAHAN', '0% 50%'], ['sachet', '1 SACHET']], 'Manis dari <b>stevia + honey</b>', [['&#129472;', '0 G LEMAK'], ['&#9889;', '42 KCAL']]],
  ['13_5BendaCheck', 't13', 120, 'SEBELUM BELI', 'CHECK 5 BENDA', 104, 'NI DULU!', 150,
    [['mesti', 'MeSTI', '22% 0%'], ['label_nutri', 'GULA', '0% 100%'], ['sachet', 'SENANG BAWA']], 'Supplement anak: <b>jangan main beli</b>', [['&#9989;', 'CHECKLIST PARENTS'], ['&#128176;', 'RM3 SEHARI']]],
  ['14_KenapaAkuPilih', 't12z', 520, 'CERITA AYAH', 'KENAPA AKU PILIH', 92, 'LIPO-KIDS?', 150,
    [['k3', 'MAKAN SENDIRI'], ['label_ingr', 'BAHAN JELAS', '0% 50%'], ['sachet', 'RM3 SEHARI']], 'Anak <b>picky eater</b>? Ini cerita aku', [['&#128106;', 'PARENTS'], ['&#128176;', 'INVESTMENT']]],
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
    const f = path.join(OUT, `LIPOKIDS_${c[0]}_Cover.jpg`);
    await p.screenshot({ path: f, type: 'jpeg', quality: 92 });
    console.log(f);
  }
  await b.close();
})();
