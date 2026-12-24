import json
def ts(t):
    h, r = divmod(t, 3600); m, r = divmod(r, 60); s, ms = divmod(r, 1)
    return f'{int(h):02}:{int(m):02}:{int(s):02},{int(round(ms*1000)):03}'
subs = json.load(open('work/subs.json', encoding='utf-8'))
with open('deliverables/subtitles.srt', 'w', encoding='utf-8') as f:
    for i, (a, b, t) in enumerate(subs, 1):
        f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n')
print(len(subs), 'cues')
