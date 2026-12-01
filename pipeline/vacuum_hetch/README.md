# Hetch wet & dry vacuum — 7 reels (~1 min)

Product facts on cards (from the seller): blower · wet vacuum · dry vacuum · tangki besar (14 liter said in video) · wayar 5 meter · pelbagai jenis kepala.

| key | story |
|-----|-------|
| h1 | Unboxing full set (X_20260217_153954) |
| h2 | Ujian sedutan — sebalang air (VID_20260218_144201) |
| h3 | Sirap tumpah atas karpet + ujian tisu/kipas (X_20260219_195550) |
| h4 | Nasi lemak tumpah (X_20260223_230230) |
| h5 | Blower + berus kecil (rail sliding door, longkang) (X_20260218_104717) |
| h6 | Kerusi kereta 8 tahun — wet vacuum montage + CC0 music bed (silent car clips) |
| h7 | Persiapan raya — highlights + full spec card + CC0 music bed |

Run: `python3 build_h.py` → `cutD.py p9/work/hK/cut.json render` → `facesD.py p9/work/hK` → `CFGMOD=h_videos renderT.py hK`.
New: keep ranges accept a gain in dB (`(clip, a, b, "keep", -8)`) to tame vacuum noise; clips without an audio track get silence;
`music=(path, volume)` adds a looped CC0 bed (FreePD "Inspiration").
