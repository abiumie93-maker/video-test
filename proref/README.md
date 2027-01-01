# STUDIO format: clean UI explainer (reference from the user, 2027-01-01)

User: "Nanti try edit video aku format macam ni.. Nampak lebih profesional.. Kau study dan analisa dulu video ni.. Dan
download apps apa yang perlu untuk edit kemas macam ni.." The reference is `ref/ref.mp4` (gitignored). It is a 37.7 s
Indonesian talking head (576×1024, 30 fps) explaining a Claude Code video-editing skill.
First real use: `plug/` ("Plug3Pin_Studio", a hands-only product demo, 55.8 s).

## What the reference does
| Time | Picture | Technique |
|---|---|---|
| 0–3.6 | Talking head in a dark room with a blue backlight | 1–3 word white captions, lower middle; a new group every ~0.5 s |
| 1.5–6 | Light canvas panel slides down over the top ~45 %; the head is pushed down | Small **italic serif lead** ("gimana Claude bisa") + **bold tight sans key word** ("ngedit video") that turns red; a row of 4 phone mockups, staggered |
| 3.6–7 | Dark glass card over the head | Prompt bar types "edit video ini" letter by letter, cursor clicks a red send button; a white pill with the user text, then a red pill "gak langsung ngedit" |
| 7–14 | Circle reveal to the canvas | Video card (shimmer + play) → thin red connector curves → 3 grey 3D folders ("agen") pop in; bullet list with a red dot on the active line and earlier lines greyed; cards drop into a folder |
| 14–18 | Canvas editor mockup | Headline swaps word by word ("sebelum render" → "cek lagi" → "benerin sendiri"); a red box and tag "kurang pas" on one clip |
| 18–22 | Talking head + glass card "Hasilnya" | Two bars: "Serapi ini" (red, full) vs "Asal ngedit" (grey, short) |
| 22–26 | Canvas | 4 small folders → red lines converge into one big folder "Flowmaster"; numbered steps 01/02/03 (big serif italic numerals), dotted connectors to white pills; "ketik [satu perintah]" with a **red highlight box** wiped in |
| 26–30 | Canvas | Hourglass with ring ripples + big % counter 0 → 100 ("sampe selesai") |
| 30–37 | Canvas → talking head | Comment mockup and DM card with a hand-drawn red ellipse |

- **Look:** canvas `#EDEDED → #E3E3E3` with big soft white/grey blobs; ink `#151517`; accent red `#EF3E2C`; grey `#8C8C92`
  for the serif lead and for inactive items. Soft 3D UI: white cards (radius 26), long soft shadows, dark glass cards
  (`rgba(22,22,26,.74)` + blur 18).
- **Fonts:** Instrument Serif italic (lead lines, numerals) + Inter Tight 800 with tight tracking (−0.045 em) for key
  words. Both OFL, in `promo/assets/fonts/`.
- **Motion:** every element enters with a y + blur fade (0.35–0.5 s, power3.out / back.out). Circle reveals in/out of
  the canvas. The top panel slides down (expo.out). There is a new visual every 1–2 s, and the picture alternates
  between talking head and canvas every 3–6 s.
- **Sound:** voice on top and no obvious music, with UI SFX: typing, mouse clicks, swishes on reveals, blips on pills,
  ticks on lists and counters.

## Tools (installed in this repo)
- `tools/studio.py`: the `Studio` helper for Hyperframes. It has these building blocks:
  - scene structure: `say` (voice + video with re-frame, `vat=` for other picture), `panel`, `canvas_in` / `canvas_out`,
    `scene`, `overlay`
  - text: `lead`, `key` (`[word]` = red), `keyswap`, `hl` (red box), `recolor`
  - canvas objects: `card`, `vcard` (video in a card), `folder`, `curve`, `bullets`, `pill` + `type`, `cursor`, `rings`,
    `counter`, `icon` (Lucide), `ring_draw`
  - over-the-footage UI: `glass` (bars), `prompt` (typing + click), `tag`, `wpill`, `stamp`, `ybtn` (beg kuning button)
  - output: `captions` (1–3 words; `capfix`, dark pill `cap dark`) and `write`
- `tools/relight.py`: turns a bright home talking head into the dark blue "studio" look (MediaPipe person mask →
  background darkened, desaturated, blue + backlight glow). It needs `pip install mediapipe opencv-python` and
  `apt-get install -y libegl1 libgles2`.
- `tools/sfx_ui.py` → `promo/assets/sfx/{key,mouse,swish,blip,tickk}.mp3` (synthesized, no samples).
- `npm i` here installs `lucide-static` (2,500+ ISC icons); `studio.icon("zap", ...)` inlines them.
- Mixing: `tools/vmix.py` + `tools/vfin.sh` (from `cuti/`, with natural sound per segment, SFX and −15 LUFS). Use
  `NOMUSIC=1` (beg kuning).

## Recipe (new video)
1. Copy `plug/tools/gen.py` (it imports `proref/tools/studio.py`). Symlink `assets/fonts` and `assets/sfx` to
   `promo/assets`, and `node_modules` to `proref/node_modules`.
2. Transcribe each clip separately (transcribe writes `transcript.json` next to the wav, so use one folder per clip).
   For long clips, re-transcribe 30 s chunks to get accurate timings.
3. Lay out the voice with `S.say(...)`. Open with a hook panel that is already on frame 0 (`panel(instant=True)`). Show
   the problem on the canvas (cards + red tags), then the solution on the footage with pills, a prompt card for "jom
   test", a panel for the price, a steps canvas with the real footage in `vcard`, a before/after canvas, the real proof
   with glass bars and a counter, then the CTA canvas (beg kuning button + cursor + APPROVED stamp) and the follow
   card.
4. Run `hyperframes lint` (0 errors) and snapshots, then `NOMUSIC=1 bash tools/vfin.sh p1 NAME`, then transcribe the
   mix to check every cut. Check the true peak is ≤ −1.5 dBTP.
