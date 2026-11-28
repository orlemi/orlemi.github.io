# -*- coding: utf-8 -*-
"""Genera MIDI originales (sin dependencias): motivo de marca, estribillo del Piloto 1 y nana.
Uso: python3 lumi-friends/tools/make_midi.py
Sirven como guía melódica para un compositor, un DAW (GarageBand, LMMS, Reaper…) o como referencia de audio para herramientas musicales.
"""
import os, struct
OUT = os.path.join(os.path.dirname(__file__), '..', '12-recursos-audiovisuales', 'midi')
os.makedirs(OUT, exist_ok=True)
TPQ = 480

def vlq(n):
    b = [n & 0x7F]; n >>= 7
    while n: b.append((n & 0x7F) | 0x80); n >>= 7
    return bytes(reversed(b))

def track(events, name):
    """events: lista de (tick_abs, bytes)"""
    data = b'\x00\xff\x03' + vlq(len(name.encode())) + name.encode()
    last = 0
    for t, ev in sorted(events, key=lambda e: (e[0], e[1][0] & 0xF0 != 0x80)):
        data += vlq(t - last) + ev; last = t
    data += b'\x00\xff\x2f\x00'
    return b'MTrk' + struct.pack('>I', len(data)) + data

def notes_to_events(seq, ch, prog, vel=80, start=0):
    """seq: lista de (nota|None|lista_acorde, pulsos)"""
    ev = [(start, bytes([0xC0 | ch, prog]))]; t = start
    for n, beats in seq:
        d = int(beats * TPQ)
        if n is not None:
            for m in (n if isinstance(n, list) else [n]):
                ev.append((t, bytes([0x90 | ch, m, vel]))); ev.append((t + int(d * .95), bytes([0x80 | ch, m, 0])))
        t += d
    return ev

def write(fname, bpm, num, den, tracks):
    tempo = int(60_000_000 / bpm)
    meta = [(0, b'\xff\x51\x03' + tempo.to_bytes(3, 'big')), (0, b'\xff\x58\x04' + bytes([num, {2: 1, 4: 2, 8: 3}[den], 24, 8]))]
    body = track(meta, 'LUMI & FRIENDS') + b''.join(track(e, n) for n, e in tracks)
    with open(os.path.join(OUT, fname), 'wb') as f:
        f.write(b'MThd' + struct.pack('>IHHH', 6, 1, len(tracks) + 1, TPQ) + body)

# 1) Motivo de marca: Sol4–Do5–Mi5 (celesta + marimba)
motif = [(67, .5), (72, .5), (76, 2)]
write('motivo-marca.mid', 100, 4, 4, [('Celesta', notes_to_events(motif, 0, 8, 90)), ('Marimba', notes_to_events(motif, 1, 12, 70))])
# versión nana (Dreams): más lenta, una octava abajo, caja de música
write('motivo-marca-dreams.mid', 60, 4, 4, [('Caja de música', notes_to_events([(55, 1), (60, 1), (64, 3)], 0, 10, 60))])

# 2) Piloto 1 — estribillo «El baile de los dinosaurios» (Fa mayor, 118 BPM)
F4, G4, A4, Bb4, C5, D5, E5, F5 = 65, 67, 69, 70, 72, 74, 76, 77
mel = [  # ¡Di-no, di-no, bai-la, bai-la!
 (F4, .5), (A4, .5), (C5, .5), (F5, .5), (E5, .5), (D5, .5), (C5, 1),
 # Mue-ve la co-la, mue-ve los pies,
 (C5, .5), (C5, .5), (A4, .5), (C5, .5), (D5, 1), (None, .5), (C5, .5), (C5, .5), (A4, .5), (G4, .5), (F4, 1), (None, .5),
 # ¡di-no, di-no, bai-la, bai-la!
 (F4, .5), (A4, .5), (C5, .5), (F5, .5), (G4 + 12, .5), (F5, .5), (D5, 1),
 # ¡El bai-le de los di-no-sau-rios es!
 (C5, .5), (D5, .5), (C5, .5), (A4, .5), (Bb4, .5), (A4, .5), (G4, .5), (E5, .5), (F5, 2)]
chords = [([53, 57, 60], 4), ([50, 53, 57], 4), ([46, 50, 53], 4), ([48, 52, 55], 4)] * 2  # F – Dm – Bb – C
bass = [(41, 1), (None, 1), (41, 1), (None, 1), (38, 1), (None, 1), (38, 1), (None, 1), (46, 1), (None, 1), (46, 1), (None, 1), (48, 1), (None, 1), (43, 1), (None, 1)] * 2
write('piloto1-estribillo-baile-dinosaurios.mid', 118, 4, 4, [
 ('Melodía (voz guía)', notes_to_events(mel, 0, 12, 95)), ('Acordes (ukelele)', notes_to_events(chords, 1, 24, 60)), ('Bajo (tuba)', notes_to_events(bass, 2, 58, 75))])

# 3) Nana «Buenas noches, estrellita» (Re mayor, 3/4, 66 BPM)
D4, E4, Fs4, G4, A4, B4, A3 = 62, 64, 66, 67, 69, 71, 57
lull = [(A4, 1), (Fs4, 1), (A4, 1), (B4, 2), (A4, 1), (G4, 1), (Fs4, 1), (E4, 1), (Fs4, 3),
        (A4, 1), (Fs4, 1), (A4, 1), (B4, 2), (A4, 1), (G4, 1), (E4, 1), (Fs4, 1), (D4, 3),
        (E4, 1), (Fs4, 1), (G4, 1), (A4, 2), (Fs4, 1), (G4, 1), (Fs4, 1), (E4, 1), (Fs4, 3),
        (A4, 1), (G4, 1), (Fs4, 1), (E4, 2), (A3, 1), (D4, 3), (None, 3)]
arp = []
for root in [50, 47, 43, 45] * 2:  # D – Bm – G – A
    third = root + (3 if root == 47 else 4)
    arp += [(root, 1), (third, 1), (root + 7, 1)] * 2
write('nana-buenas-noches-estrellita.mid', 66, 3, 4, [('Melodía (caja de música)', notes_to_events(lull, 0, 10, 55)), ('Arpa', notes_to_events(arp, 1, 46, 45))])
print('MIDI generados en', os.path.abspath(OUT), os.listdir(OUT))
