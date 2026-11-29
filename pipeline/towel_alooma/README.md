# ALOOMA towel reels (2 × ~1 min)

- `t_videos.py` – per-video config: hook title, source ranges (`"keep"` = action shot kept as-is), B-roll cutaways, info cards, keywords, transcript fixes.
- `cutD.py` – cuts the ranges, shortens pauses, applies per-clip A/V sync shift, writes `edit.json` + `speaker.mov`.
- `renderT.py KEY` – bright/clear grade, hook title at the front, animated subtitles (white + aqua keywords, navy outline), punch zooms, B-roll, infographic cards, synthesized SFX, loudness -14 LUFS.

Steps: build `cut.json` from `t_videos.py` → `cutD.py cut.json render` → `facesD.py WORK` → `renderT.py t1|t2`.

## Lovely Lace air freshener (a1)
- `a_videos.py` – config (`CFGMOD=a_videos renderT.py a1`): `zoom="strong"` = zoom in/out alternation + keyword punch-ins,
  `calm` ranges keep product close-ups unzoomed, photo B-roll (`img`) on blurred background, extra SFX (spray, sparkle, click, zoom).
