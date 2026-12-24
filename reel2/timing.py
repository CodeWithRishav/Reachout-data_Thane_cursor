"""Builds voiceover_raw.wav from the per-sentence TTS files and timing.json (scene boundaries + absolute word times)."""
import json, subprocess, os
from script import SENT
GAP, SCENE_GAP, LEAD, TAIL, PRE, PAUSE_KEEP = 0.26, 0.55, 0.60, 1.40, 0.32, 0.35

def ff(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)

os.makedirs('work/vo/cut', exist_ok=True)
t = LEAD
sent, pieces = [], []
for i, (sc, roman, _) in enumerate(SENT):
    ev = json.load(open(f'work/vo/s{i}.json', encoding='utf-8'))
    toks = roman.split()
    a = ev[0]['t'] - 0.04
    b = ev[-1]['t'] + ev[-1]['d'] + 0.08
    cut_at = None
    for k in range(1, len(ev)):
        if ev[k]['t'] - (ev[k-1]['t'] + ev[k-1]['d']) > 0.9:
            cut_at = k
    segs = [(a, b)]
    if cut_at is not None:
        segs = [(a, ev[cut_at-1]['t'] + ev[cut_at-1]['d'] + 0.05), (ev[cut_at]['t'] - (PAUSE_KEEP - 0.05), b)]
    out = []
    for j, (x, y) in enumerate(segs):
        f = f'work/vo/cut/s{i}_{j}.wav'
        ff('-i', f'work/vo/s{i}.mp3', '-ss', f'{x:.3f}', '-t', f'{y-x:.3f}', '-ar', '48000', '-ac', '1', f)
        out.append(f)
    if len(out) > 1:
        lst = f'work/vo/cut/s{i}.txt'
        open(lst, 'w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in out))
        ff('-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', f'work/vo/cut/s{i}.wav')
    else:
        os.replace(out[0], f'work/vo/cut/s{i}.wav')
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'work/vo/cut/s{i}.wav'], capture_output=True, text=True).stdout)
    W = []
    for k, e in enumerate(ev):
        tt = e['t'] - a
        if cut_at is not None and k >= cut_at:
            tt = (segs[0][1] - a) + (PAUSE_KEEP - 0.05) + (e['t'] - ev[cut_at]['t'])
        W.append({'w': toks[k], 't': round(t + tt, 3), 'd': round(e['d'], 3)})
    sent.append({'i': i, 'scene': sc, 'start': round(t, 3), 'end': round(t + dur, 3), 'words': W})
    pieces.append((t, f'work/vo/cut/s{i}.wav'))
    nxt = SENT[i+1][0] if i + 1 < len(SENT) else sc
    t += dur + (SCENE_GAP if nxt != sc else GAP)
total = sent[-1]['end'] + TAIL
scenes = []
for n in range(1, 9):
    ss = [s for s in sent if s['scene'] == n]
    a = 0.0 if n == 1 else ss[0]['start'] - PRE
    nxt = [s for s in sent if s['scene'] == n + 1]
    b = total if not nxt else nxt[0]['start'] - PRE
    scenes.append({'n': n, 'a': round(a, 3), 'b': round(b, 3)})
json.dump({'total': round(total, 3), 'scenes': scenes, 'sentences': sent}, open('timing.json', 'w'), ensure_ascii=False, indent=1)
inputs, filt = [], []
for k, (st, f) in enumerate(pieces):
    inputs += ['-i', f]
    filt.append(f'[{k}:a]adelay={int(st*1000)}|{int(st*1000)}[a{k}]')
mix = ''.join(f'[a{k}]' for k in range(len(pieces))) + f'amix=inputs={len(pieces)}:normalize=0,apad=whole_dur={total:.3f},atrim=0:{total:.3f}[o]'
ff(*inputs, '-filter_complex', ';'.join(filt) + ';' + mix, '-map', '[o]', '-ar', '48000', 'work/voiceover_raw.wav')
print('total', total)
for s in scenes: print(s)
for s in sent: print(s['i'], s['scene'], s['start'], s['end'])
