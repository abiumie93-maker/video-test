import re, sys, subprocess, html, json
for q in sys.argv[1:]:
    s = subprocess.run(["curl", "-sSL", "-m", "30", "-A", "Mozilla/5.0", f"https://mixkit.co/free-sound-effects/{q}/"], capture_output=True, text=True).stdout
    items = re.findall(r'data-audio-player-preview-url-value="(https://assets\.mixkit\.co/active_storage/sfx/(\d+)/\d+-preview\.mp3)".*?<h2[^>]*>\s*([^<]+?)\s*</h2>', s, re.S)
    if not items:   # fallback: pair ids with titles in order
        ids = re.findall(r'sfx/(\d+)/\d+-preview\.mp3', s); titles = re.findall(r'class="item-grid-card__title"[^>]*>\s*([^<]+?)\s*<', s)
        items = [(None, i, t) for i, t in zip(dict.fromkeys(ids), titles)]
    lic = set(re.findall(r'data-license="(\w+)"', s))
    print(f"## {q} {lic}")
    for _, i, t in items[:24]: print(f"  {i}: {html.unescape(t)}")
