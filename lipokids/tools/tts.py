"""Malay AI narrator (Microsoft Edge neural TTS via edge-tts) -> assets/tts/<hash>.wav (48 kHz stereo, -17 LUFS), cached.
  from tts import say_tts; path, dur = say_tts("Teks...", voice="ms-MY-YasminNeural")
Needs `pip install edge-tts`; the session proxy CA is passed in by pointing certifi at /root/.ccr/ca-bundle.crt."""
import asyncio, hashlib, os, subprocess, json
import certifi
CA = "/root/.ccr/ca-bundle.crt"
if os.path.exists(CA):
    certifi.where = lambda: CA
import edge_tts

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICE = "ms-MY-OsmanNeural"   # male Malay source; converted to his own voice (tools/myvoice.py) when that file exists
RATE = "+12%"


def dur_of(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def say_tts(text, voice=VOICE, rate=RATE):
    h = hashlib.md5(f"{voice}|{rate}|{text}".encode()).hexdigest()[:12]
    rel = f"assets/tts/{h}.wav"
    out = os.path.join(ROOT, rel)
    if not os.path.exists(out):
        mp3 = out[:-4] + ".mp3"
        for k in range(4):
            try:
                asyncio.run(edge_tts.Communicate(text, voice, rate=rate).save(mp3))
                break
            except Exception:
                if k == 3:
                    raise
        # trim leading/trailing silence, -17 LUFS, 48k stereo
        af = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,"
              "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.08,areverse,"
              "loudnorm=I=-17:TP=-2:LRA=11")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-nostdin", "-i", mp3, "-af", af, "-ar", "48000", "-ac", "2", out], check=True)
        os.remove(mp3)
        open(out[:-4] + ".txt", "w").write(text)
    mine = os.path.join(ROOT, "assets", "tts", "mine", f"{h}.wav")   # same line in his voice (tools/myvoice.py)
    if os.path.exists(mine):
        rel, out = f"assets/tts/mine/{h}.wav", mine
    return rel, round(dur_of(out), 3)


if __name__ == "__main__":
    import sys
    print(say_tts(" ".join(sys.argv[1:]) or "Hari ni kita baca label belakang kotak Lipo Kids, satu per satu."))
