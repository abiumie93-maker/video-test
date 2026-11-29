# Swiss Thomas wet & dry cordless vacuum + mop — 5 reels (~1 min each)

| key | story | main clips |
|-----|-------|-----------|
| v1 | Eksperimen 4 bahan (jem, sos cili, kicap, telur) | 174125, X_205415, X_213215, 091506 |
| v2 | Cabaran berani mati — sedut telur | 210142, 210409 |
| v3 | Unboxing + cara pasang | X_221149, 091802 |
| v4 | Self cleaning + cara cuci + tangki 480ml | 210746, 210409, 091506 |
| v5 | Vacuum jalan sendiri (teman bergerak) + wet/dry + harga | 1347xx, 091802, X_213215 |

Pipeline: `python3 build_v.py` → `cutD.py p7/work/vK/cut.json render` → `facesD.py p7/work/vK` → `CFGMOD=v_videos renderT.py vK`.

Sound effects: real recordings from Mixkit (Mixkit Sound Effects Free License — free for commercial use incl. social media
and online marketing ads, no attribution; may not be redistributed on their own). IDs used are in `sfx_info.json`;
download `https://assets.mixkit.co/active_storage/sfx/<id>/<id>-preview.mp3`. Placement per scene: intro hit on the hook,
swoosh on scene changes / B-roll, vacuum-swoosh on suction moments, liquid bubble on jem/sos/kicap/air, switch tap on
button/tekan, click on klik/lock, sparkle on results, confirmation tones on ✓ card rows, coins on "beg kuning".
