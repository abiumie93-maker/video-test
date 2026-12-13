# sikat/: GOKOCO Smart Massage Comb — talking-head promo (1 video, 62.6 s, beg kuning + FOLLOW)

Brief (2026-12-13): hook 3 s, his talking clip as the main track with zoom on stressed words, product clips as B-roll on
each feature, Malay captions, SFX + ORIGINAL music that TikTok won't mute, new cover with his face.

    bash tools/conv.sh                       # raw -> assets/footage (m = 3-min selfie review, p<HHMMSS> = product close-ups)
    npx hyperframes@0.9.79 transcribe assets/a16_m.wav --model medium --language ms   # -> assets/tr_m.json
    python3 tools/mkwords.py                 # -> transcript.json (Gokoco, wife, checkout, penyerapan fixes)
    python3 tools/music.py 76.8              # -> assets/music/original.wav (synthesized from scratch, no samples)
    python3 tools/gen.py                     # -> v1/
    NOMUSIC= bash tools/fin.sh v1 SIKAT_GokocoSmartComb   # render + mix WITH the original music (fin.sh default = no music)
    bash tools/covers.sh                     # -> covers/SIKAT_GokocoSmartComb_Cover.jpg

raw/snaptik_*.mp4 = someone else's TikTok (watermark "Dilarang Reupload"): reference only, not used.
Music: `tools/music.py` writes an original track (keys, bass, kick/clap/hats, pluck; 100 BPM, F-G-Em-Am), deterministic.
No third-party recording, so there's nothing for TikTok's sound matching to flag (the FreePD CC0 tracks got muted).
