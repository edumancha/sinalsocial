import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.io import wavfile
SR = 44100; D = 15.5; N = int(SR * D)
t = np.arange(N) / SR
rng = np.random.default_rng(11)
mix = np.zeros((N, 2))

def f(n): return 440 * 2 ** ((n - 69) / 12)
def env(start, dur, a=.02, r=.3):
    e = np.zeros(N); i0 = int(start * SR); i1 = min(N, int((start + dur) * SR))
    tt = np.arange(i1 - i0) / SR
    e[i0:i1] = np.minimum(1, tt / a) * np.exp(-tt / r) if r else np.minimum(1, tt / a)
    return e
def lp(x, fc, order=2):
    return sosfilt(butter(order, fc, 'low', fs=SR, output='sos'), x)

# pad chords: (start, end, midi notes)
chords = [(0, 2.6, [50, 62, 65, 69, 72]), (2.6, 5.0, [46, 58, 62, 65, 69]), (5.0, 7.4, [48, 60, 64, 67, 71]),
          (7.4, 9.8, [45, 57, 60, 64, 67]), (9.8, 12.4, [43, 55, 59, 62, 67]), (12.4, 15.5, [48, 55, 60, 64, 67, 72])]
pad = np.zeros(N)
for s, e, notes in chords:
    i0, i1 = int(s * SR), int(min(D, e + .4) * SR); tt = np.arange(i1 - i0) / SR
    w = np.minimum(1, tt / .35) * np.minimum(1, (i1 - i0 - np.arange(i1 - i0)) / SR / .4)
    seg = np.zeros(i1 - i0)
    for n in notes:
        for det in (-0.12, 0.12):
            fr = f(n + det / 1)
            seg += (np.sin(2 * np.pi * fr * tt) + .35 * np.sin(4 * np.pi * fr * tt) + .15 * np.sin(6 * np.pi * fr * tt)) / len(notes)
    pad[i0:i1] += seg * w
pad = lp(pad, 2200) * (0.5 + 0.5 * np.minimum(1, t / 2.5))
mix[:, 0] += pad * .55; mix[:, 1] += np.roll(pad, 300) * .55

# arpeggio bells from 3.2
arp_notes = {0.3: [74, 77, 81, 86], 2.6: [70, 74, 77, 82], 5.0: [72, 76, 79, 84], 7.4: [69, 72, 76, 81], 9.8: [67, 71, 74, 79], 12.4: [72, 76, 79, 84]}
step = 60 / 120 / 2
for s, ns in arp_notes.items():
    k = 0; tt0 = s
    end = min(s + 2.3, 15.0) if s < 12.4 else 14.6
    while tt0 < end:
        n = ns[k % 4]; e = env(tt0, 1.2, .003, .35)
        b = (np.sin(2 * np.pi * f(n) * t) + .3 * np.sin(2 * np.pi * f(n) * 2.01 * t)) * e * .16
        pan = .5 + .35 * np.sin(k)
        mix[:, 0] += b * (1 - pan); mix[:, 1] += b * pan
        k += 1; tt0 += step

# kick pulse 6.0 - 12.6
beat = 60 / 120
kt = 2.6
while kt < 12.3:
    i0 = int(kt * SR); L = int(.35 * SR); tt = np.arange(L) / SR
    fr = 45 + 90 * np.exp(-tt * 30); ph = 2 * np.pi * np.cumsum(fr) / SR
    k = np.sin(ph) * np.exp(-tt * 9) * .7
    mix[i0:i0 + L, 0] += k[:N - i0]; mix[i0:i0 + L, 1] += k[:N - i0]
    kt += beat

# risers (noise swell) before transitions + impacts
noise = rng.standard_normal(N)
for ts in [2.6, 5.0, 7.4, 9.8, 12.4]:
    a = ts - 0.9; i0, i1 = int(a * SR), int(ts * SR); tt = np.arange(i1 - i0) / SR
    sw = noise[i0:i1] * (tt / .9) ** 2
    sw = sosfilt(butter(2, [800, 7000], 'band', fs=SR, output='sos'), sw) * .35
    mix[i0:i1, 0] += sw; mix[i0:i1, 1] += sw[::-1] * .8 + sw * .2
for ts, g in [(0.05, .7), (2.6, .8), (5.0, .5), (7.4, .5), (9.8, .7), (12.4, 1.1)]:
    i0 = int(ts * SR); L = int(2.5 * SR); L = min(L, N - i0); tt = np.arange(L) / SR
    boom = np.sin(2 * np.pi * (38 + 40 * np.exp(-tt * 8)) * tt) * np.exp(-tt * 2.2)
    hit = lp(noise[i0:i0 + L], 3000) * np.exp(-tt * 6) * .4
    mix[i0:i0 + L, 0] += (boom * .8 + hit) * g; mix[i0:i0 + L, 1] += (boom * .8 + hit) * g
# shimmer at start
e = env(0.15, 3, 1.2, 1.5)
sh = sum(np.sin(2 * np.pi * f(n) * t) for n in (88, 93, 95)) * e * .03
mix[:, 0] += sh; mix[:, 1] += np.roll(sh, 500)

# reverb
L = int(2.2 * SR); tt = np.arange(L) / SR
for ch in range(2):
    ir = rng.standard_normal(L) * np.exp(-tt * 3.2); ir = lp(ir, 5000); ir /= np.sqrt((ir ** 2).sum())
    wet = fftconvolve(mix[:, ch], ir)[:N]
    mix[:, ch] = mix[:, ch] * .8 + wet * .45
# fade + normalize
fade = np.ones(N); fo = int(1.2 * SR); fade[-fo:] = np.linspace(1, 0, fo) ** 1.5
mix *= fade[:, None]
mix = np.tanh(mix / np.abs(mix).max() * 1.4) ; mix /= np.abs(mix).max(); mix *= 0.89
wavfile.write('/home/claude/reel/music2.wav', SR, (mix * 32767).astype(np.int16))
print('ok')
