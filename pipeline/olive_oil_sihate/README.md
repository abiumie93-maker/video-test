# sihaté Extra Virgin Olive Oil — 4 reels

| key | story | clips | length |
|-----|-------|-------|--------|
| o1 | Hari ke-13: early harvest (dewasa) + for kids, 10ml, perut kosong | VID_20261026_231702 + product B-roll | ~1:00 |
| o2 | Hari ke-6 bersama anak (Pia boleh minum), 5/10/15ml | X_20261017_125210 | ~0:55 |
| o3 | Voice over isteri — 2 clips combined (hari ke-14 + kawalan gula) | VID_20261027_235236 + VID_20261027_235322 | ~1:22 |
| o4 | Hari ke-7 dalam kereta (music-only edit): audio kept continuous, contiguous "keep" pieces for zoom changes, cards restate its own captions | X_20261018_131551 | 1:01 |

Run: `python3 build_o.py` → `cutD.py p8/work/oK/cut.json render` → `facesD.py p8/work/oK` → `CFGMOD=o_videos renderT.py oK`.
New options in renderT: `hook_dur`, `zoomlv`, `hook_y`, `anchor`; cutD skips fades between contiguous pieces of the same clip.
