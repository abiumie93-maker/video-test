import json,sys
for f in sys.argv[1:]:
    d=json.load(open(f)); ws=d if isinstance(d,list) else d.get('words',d.get('segments',[]))
    print('==',f.split('/')[-1]); line=[];t0=None
    for w in ws:
        if t0 is None: t0=w['start']
        line.append(w.get('text',w.get('word','')).strip())
        if len(line)>=12 or w.get('text','').strip().endswith(('.','?','!')):
            print(f"{t0:6.2f}-{w['end']:6.2f} "+' '.join(line)); line=[];t0=None
    if line: print(f"{t0:6.2f}-{ws[-1]['end']:6.2f} "+' '.join(line))
