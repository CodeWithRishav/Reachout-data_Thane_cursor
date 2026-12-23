"""Builds the voiceover track (voiceover.wav) from the per-sentence TTS files and writes timing.json
(scene boundaries + absolute word times) that build.py and mix.py both read."""
import json, subprocess, os
GAP = 0.28        # pause between sentences
LEAD = 0.50       # first word starts here
TAIL = 1.10       # silence after the last word (CTA stays on screen)
SCENE_PRE = 0.30  # a scene starts this long before its sentence
PAUSE_KEEP = 0.35 # the long "?" pause in sentence 7 is shortened to this

def ff(*a):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)

pieces, words, sent = [], [], []
t = LEAD
os.makedirs('work/vo/cut', exist_ok=True)
for i in range(1, 8):
    ev = json.load(open(f'work/vo/s{i}.json', encoding='utf-8'))
    a = ev[0]['t'] - 0.04
    b = ev[-1]['t'] + ev[-1]['d'] + 0.08
    segs = [(a, b)]
    cut_at = None
    for k in range(1, len(ev)):
        gap = ev[k]['t'] - (ev[k-1]['t'] + ev[k-1]['d'])
        if gap > 0.9:
            cut_at = k
    parts = []
    if cut_at is not None:
        e1 = ev[cut_at-1]['t'] + ev[cut_at-1]['d'] + 0.05
        s2 = ev[cut_at]['t'] - (PAUSE_KEEP - 0.05)
        segs = [(a, e1), (s2, b)]
    out, off = [], 0.0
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
    for e in ev:
        # map the original word time into the cut clip
        tt = e['t'] - a
        if cut_at is not None and e['t'] >= ev[cut_at]['t']:
            tt = (segs[0][1] - a) + (PAUSE_KEEP - 0.05) + (e['t'] - ev[cut_at]['t'])
        W.append({'w': e['w'], 't': round(t + tt, 3), 'd': round(e['d'], 3)})
    sent.append({'i': i, 'start': round(t, 3), 'end': round(t + dur, 3), 'words': W})
    pieces.append((t, f'work/vo/cut/s{i}.wav'))
    t += dur + GAP
total = sent[-1]['end'] + TAIL
scenes = []
for k, s in enumerate(sent):
    a = 0.0 if k == 0 else s['start'] - SCENE_PRE
    b = total if k == len(sent) - 1 else sent[k+1]['start'] - SCENE_PRE
    scenes.append({'n': k + 1, 'a': round(a, 3), 'b': round(b, 3)})
json.dump({'total': round(total, 3), 'scenes': scenes, 'sentences': sent}, open('timing.json', 'w'), ensure_ascii=False, indent=1)

inputs, filt = [], []
for k, (st, f) in enumerate(pieces):
    inputs += ['-i', f]
    filt.append(f'[{k}:a]adelay={int(st*1000)}|{int(st*1000)}[a{k}]')
mix = ''.join(f'[a{k}]' for k in range(len(pieces))) + f'amix=inputs={len(pieces)}:normalize=0,apad=whole_dur={total:.3f},atrim=0:{total:.3f}[o]'
ff(*inputs, '-filter_complex', ';'.join(filt) + ';' + mix, '-map', '[o]', '-ar', '48000', 'work/voiceover_raw.wav')
print('total', total)
for s in scenes: print(s)
