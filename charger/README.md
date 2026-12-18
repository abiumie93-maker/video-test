# GOOJODOQ HD002: auto release charger (2026-12-18)

Brief: "Buatkan 1 video padat pasal auto release charger dari GOOJODOQ HD002 / Support 100W / Auto-Disconnect Charging
Head / Auto ejects or disconnects when your device reaches full charge. Guna video yang ada ni.. Video 1 minit je",
plus "Aku baru masukkan 1 lagi video.. untuk fungsi auto eject.. nanti masukkan sekali" (h1218).

Format: **TOUR** (default, see CLAUDE.md), beg kuning, NO music (voice + SFX), cover `covers/GOOJODOQ_AutoRelease_Cover.jpg`.

    bash dl.sh && bash tools/conv.sh && bash tools/tr.sh && python3 tools/mkwords.py
    cp -r ../lipo6/tools/models tools/          # cutout model (not committed twice)
    python3 tools/gen_c.py && bash tools/fin.sh c1 GOOJODOQ_AutoRelease && bash tools/covers.sh

Edit plan, cuts and why: docstring of `tools/gen_c.py`.
