# -*- coding: utf-8 -*-
"""Renderiza los MIDI a WAV con un sintetizador sencillo tipo marimba/celesta (solo para escucha previa, no es el máster).
Uso: python3 lumi-friends/tools/render_midi_preview.py   (requiere: pip install mido numpy)"""
import glob, os, wave
import mido, numpy as np
SR = 44100
BASE = os.path.join(os.path.dirname(__file__), '..', '12-recursos-audiovisuales')
for f in sorted(glob.glob(os.path.join(BASE, 'midi', '*.mid'))):
    m = mido.MidiFile(f); notes, t, on = [], 0.0, {}
    for msg in m:
        t += msg.time
        if msg.type == 'note_on' and msg.velocity > 0: on[(msg.channel, msg.note)] = (t, msg.velocity)
        elif msg.type in ('note_off', 'note_on') and (msg.channel, msg.note) in on:
            s, v = on.pop((msg.channel, msg.note)); notes.append((s, t, msg.note, v, msg.channel))
    buf = np.zeros(int((m.length + 2.5) * SR))
    for s, e, n, v, ch in notes:
        fr = 440 * 2 ** ((n - 69) / 12); dur = max(e - s, 0.15) + 1.2
        tt = np.arange(int(dur * SR)) / SR
        decay = np.exp(-tt * (3.5 if ch == 0 else 2.2))
        wav = (np.sin(2 * np.pi * fr * tt) + .35 * np.sin(2 * np.pi * fr * 4 * tt) * np.exp(-tt * 9)) * decay
        wav *= np.minimum(1, tt / .005) * (v / 127) * (.5 if ch == 0 else .28)
        i = int(s * SR); buf[i:i + len(wav)] += wav[:len(buf) - i]
    buf = buf / (np.abs(buf).max() + 1e-9) * 0.7
    out = os.path.join(BASE, 'audio-previo', os.path.basename(f).replace('.mid', '.wav'))
    with wave.open(out, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf * 32767).astype(np.int16).tobytes())
    print(os.path.basename(out), f"{len(buf)/SR:.1f}s")
