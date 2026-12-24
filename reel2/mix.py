#!/usr/bin/env python3
"""Audio: synthesises the ambient music bed + the UI sound effects, ducks the music under the narration and writes
deliverables/voiceover.wav and work/final_audio.wav (narration + music + sfx, loudness-normalised)."""
import json
import os
import subprocess
import numpy as np

SR = 48000
TM = json.load(open('timing.json', encoding='utf-8'))
DUR = TM['total']
N = int(DUR * SR) + SR
rng = np.random.default_rng(7)
SKILL_SFX = os.path.expanduser('~/.cursor/skills/video-edit/assets/template/assets/sfx')
os.makedirs('deliverables', exist_ok=True)


def load(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def env_adsr(n, a, d, s, r):
    e = np.ones(n)
    na, nd, nr = int(a * SR), int(d * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na, endpoint=False)
    e[na:na + nd] = np.linspace(1, s, nd)
    e[na + nd:] = s
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr)
    return e


def bandpass(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def reverb(x, tail=2.2, wet=.35, seed=3):
    r = np.random.default_rng(seed)
    n = int(tail * SR)
    ir = r.standard_normal(n) * np.exp(-np.linspace(0, 6.5, n))
    ir = bandpass(ir, 200, 7000)
    ir /= np.sqrt((ir ** 2).sum())
    L = len(x) + n
    y = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L)[:len(x)]
    return x * (1 - wet) + y * wet * 2.2


# ------------------------------------------------------------------------------------------------ music
def music():
    bpm = 92
    beat = 60 / bpm
    out = np.zeros(N)
    t_full = np.arange(N) / SR
    chords = [[110.0, 164.81, 196.0, 246.94, 261.63],      # Am9
              [87.31, 130.81, 164.81, 220.0, 261.63],      # Fmaj7
              [130.81, 196.0, 246.94, 329.63],             # Cmaj7
              [98.0, 146.83, 196.0, 246.94, 293.66]]       # G6
    bar = beat * 8
    pad = np.zeros(N)
    nbars = int(DUR / bar) + 2
    for b in range(nbars):
        ch = chords[b % 4]
        i0, i1 = int(b * bar * SR), min(N, int((b + 1) * bar * SR + 1.2 * SR))
        if i0 >= N:
            break
        tt = t_full[i0:i1] - b * bar
        seg = np.zeros(i1 - i0)
        for f in ch:
            for det in (-0.004, 0.0, 0.004):
                ff = f * (1 + det)
                for h, amp in ((1, 1.0), (2, .35), (3, .16), (4, .07)):
                    seg += amp * np.sin(2 * np.pi * ff * h * tt + rng.uniform(0, 6.28)) / len(ch)
        e = env_adsr(len(seg), 1.6, .5, .85, int(1.2 * SR) / SR)
        pad[i0:i1] += seg * e
    pad *= 0.5 * (1 + 0.12 * np.sin(2 * np.pi * t_full / 11))
    out += pad * .55

    # soft pulse: low thump on beats 1 and 3, a faint tick on the off-beats
    for k in range(int(DUR / beat) + 1):
        t0 = k * beat
        i0 = int(t0 * SR)
        if i0 >= N - SR:
            break
        if k % 4 in (0, 2):
            n = int(.32 * SR)
            tt = np.arange(n) / SR
            f = 52 + 70 * np.exp(-tt * 22)
            th = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
            out[i0:i0 + n] += th * .30
        if k % 2 == 1:
            n = int(.05 * SR)
            tk = bandpass(rng.standard_normal(n), 6000, 11000) * np.exp(-np.arange(n) / SR * 90)
            out[i0:i0 + n] += tk * .035

    # sparse pluck motif (pentatonic of A minor) with a ping-pong echo
    scale = [220.0, 246.94, 261.63, 329.63, 392.0, 440.0, 493.88, 523.25]
    pat = [0, None, 4, None, 5, None, 3, None, 2, None, 4, None, 7, None, 5, None]
    pl = np.zeros(N)
    for k in range(int(DUR / (beat / 2)) + 1):
        j = pat[k % 16]
        if j is None or (k // 16) % 2 == 0 and k % 16 > 8:
            continue
        i0 = int(k * beat / 2 * SR)
        if i0 >= N - SR:
            break
        n = int(1.1 * SR)
        tt = np.arange(n) / SR
        f = scale[j]
        w = np.sin(2 * np.pi * f * tt) + .3 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 8)
        pl[i0:i0 + n] += w * np.exp(-tt * 5.5) * (.10 if k % 4 else .13)
    echo = np.zeros(N)
    d = int(beat * .75 * SR)
    echo[d:] += pl[:-d] * .45
    echo[2 * d:] += pl[:-2 * d] * .22
    out += pl + echo

    out = reverb(out, 2.4, .32)
    fade_in = np.clip(t_full / 1.6, 0, 1) ** 1.5
    fade_out = np.clip((DUR + .1 - t_full) / 2.6, 0, 1) ** 1.3
    out *= fade_in * fade_out
    return out / (np.abs(out).max() + 1e-9)


# ------------------------------------------------------------------------------------------------ sfx
def synth(name):
    if name == 'paper':
        n = int(.55 * SR)
        x = bandpass(rng.standard_normal(n), 1500, 9000)
        e = np.exp(-np.arange(n) / SR * 7) * (0.5 + 0.5 * np.abs(np.sin(np.arange(n) / SR * 38)))
        return x * e * 1.5
    if name == 'key':
        n = int(.06 * SR)
        tt = np.arange(n) / SR
        return (bandpass(rng.standard_normal(n), 1800, 7000) * np.exp(-tt * 140) + np.sin(2 * np.pi * 190 * tt) * np.exp(-tt * 90) * .6) * .9
    if name == 'stamp':
        n = int(.5 * SR)
        tt = np.arange(n) / SR
        return (np.sin(2 * np.pi * (70 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 12) * .9
                + bandpass(rng.standard_normal(n), 400, 3500) * np.exp(-tt * 60) * .5)
    if name == 'tap':
        n = int(.05 * SR)
        tt = np.arange(n) / SR
        return np.sin(2 * np.pi * 1250 * tt) * np.exp(-tt * 110) * .6 + bandpass(rng.standard_normal(n), 2500, 8000) * np.exp(-tt * 200) * .3
    if name == 'chime':
        n = int(1.0 * SR)
        tt = np.arange(n) / SR
        a = np.sin(2 * np.pi * 880 * tt) * np.exp(-tt * 5)
        b = np.zeros(n)
        s = int(.11 * SR)
        b[s:] = (np.sin(2 * np.pi * 1318.5 * tt[:-s]) * np.exp(-tt[:-s] * 4.5))
        return (a + b) * .5
    if name == 'accent':
        n = int(3.2 * SR)
        tt = np.arange(n) / SR
        x = np.zeros(n)
        for f, a in ((220, .7), (329.63, .6), (440, .5), (659.25, .35), (987.77, .2)):
            x += a * np.sin(2 * np.pi * f * tt) * np.exp(-tt * (1.6 + f / 900)) * (1 - np.exp(-tt * 60))
        return x * .6
    path = os.path.join(SKILL_SFX, ('whoosh-short' if name == 'whoosh' else name) + '.mp3')
    x = load(path)
    return x * (1.6 if name == 'whoosh' else 1.0)


def sfx_track():
    cues = json.load(open('work/sfx_cues.json'))
    tr = np.zeros(N)
    cache = {}
    for name, t, vol in cues:
        if name not in cache:
            x = synth(name)
            cache[name] = x / (np.abs(x).max() + 1e-9)
        x = cache[name] * vol * .55
        i0 = int(t * SR)
        if i0 < 0 or i0 >= N:
            continue
        m = min(len(x), N - i0)
        tr[i0:i0 + m] += x[:m]
    return tr


# ------------------------------------------------------------------------------------------------ mix
def write(path, x, stereo=True):
    x = np.clip(x, -1, 1)
    if stereo:
        x = np.stack([x, x], 1)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2' if stereo else '1', '-i', '-', path],
                   input=x.astype(np.float32).tobytes(), check=True)


vo_raw = load('work/voiceover_raw.wav')
vo_raw = np.pad(vo_raw, (0, max(0, N - len(vo_raw))))[:N]
# narration: high-pass, gentle compression via ffmpeg, peak ~ -3 dB
write('work/vo_in.wav', vo_raw, stereo=False)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/vo_in.wav', '-af',
                'highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=3,'
                'equalizer=f=3200:t=q:w=1.2:g=1.5,alimiter=limit=0.8', '-ar', str(SR), '-ac', '1', 'work/vo_proc.wav'], check=True)
vo = load('work/vo_proc.wav')
vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]
write('deliverables/voiceover.wav', vo[:int(DUR * SR)])

mus = music()
sx = sfx_track()
# ducking: music follows the inverse of the narration envelope
w = int(.03 * SR)
env = np.sqrt(np.convolve(vo ** 2, np.ones(w) / w, 'same'))
env = env / (np.percentile(env, 99) + 1e-9)
env = np.clip(env * 2.2, 0, 1)
k_att, k_rel = np.exp(-1 / (.12 * SR)), np.exp(-1 / (.55 * SR))
sm = np.zeros(N)
c = 0.0
for i in range(0, N, 1):
    pass
# vectorised smoothing at 1 kHz control rate
step = SR // 1000
ctl = env[::step]
sm_c = np.zeros(len(ctl))
c = 0.0
ka, kr = np.exp(-1 / (.12 * 1000)), np.exp(-1 / (.55 * 1000))
for i, v in enumerate(ctl):
    c = v + (c - v) * (ka if v > c else kr)
    sm_c[i] = c
sm = np.interp(np.arange(N), np.arange(len(ctl)) * step, sm_c)
duck = 1 - .62 * sm

voice_rms = np.sqrt((vo[np.abs(vo) > .02] ** 2).mean())
mus_gain = voice_rms * 10 ** (-12.5 / 20) / np.sqrt((mus ** 2).mean())
sfx_gain = .7
mix = vo + mus * mus_gain * duck + sx * sfx_gain * (1 - .25 * sm)
mix = mix[:int(DUR * SR)]
write('work/premix.wav', mix)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/premix.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=7', '-ar', str(SR), 'work/final_audio.wav'], check=True)
write('deliverables/music_bed.wav', mus[:int(DUR * SR)] * .9)
print('audio ok', DUR)
