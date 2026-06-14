import ctypes
import time
import sys

winmm = ctypes.windll.winmm
hmidi = ctypes.c_void_p()
winmm.midiOutOpen(ctypes.byref(hmidi), 0, 0, 0, 0)

def send_midi(msg): winmm.midiOutShortMsg(hmidi, msg)
def note_on(channel, n, v=100): send_midi(0x90 | channel | (n << 8) | (v << 16))
def note_off(channel, n): send_midi(0x80 | channel | (n << 8))

# 0번 채널: 멜로디 (Violin)
# 1번 채널: 코드 반주 (Acoustic Grand)
# 2번 채널: 베이스 (Acoustic Bass)
# 3번 채널: 간주 멜로디 (Overdriven Guitar)
# 9번 채널: 드럼
send_midi(0xC0 | 0 | (40 << 8)) # Violin
send_midi(0xC0 | 1 | (0 << 8))  # Piano
send_midi(0xC0 | 2 | (32 << 8)) # Bass
send_midi(0xC0 | 3 | (29 << 8)) # Overdriven Guitar

E4=64; Fs4=66; Gs4=68; A4=69; B4=71; Cs4=61; Ds4=63; C5=72; Cs5=73
Ds5=75; E5=76; Fs5=78; Gs5=80; A5=81; B5=83
BD=35; SN=38; CH=42; CR=49

bpm = 100
beat = 60.0 / bpm
s = beat / 4
e = beat / 2
q = beat
h = beat * 2
dh = beat * 3
w = beat * 4

parts_melody = {
    'V1': [(None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e), (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q), (E4, h), (None, h)],
    'V2': [(None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e), (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q), (E4, dh), (None, q)],
    'PC': [(E4, e), (E4, e), (E4, e), (E4, e), (Fs4, q), (None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e + q), (None, e), (E4, e), (E4, e), (E4, e), (E4, e), (Fs4, q), (None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (Cs5, e + q), (None, e)],
    'CH': [(E4, e), (E4, e), (E4, e), (E4, e), (Fs4, q), (Fs4, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, q), (E4, e), (E4, e), (None, e), (Fs4, e), (Fs4, e), (Fs4, e), (Fs4, q), (Fs4, q), (B4, dh), (None, e), (E4, e)],
    'O1': [(None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e), (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q), (E4, h), (None, q), (None, e), (E4, e)],
    'O2': [(None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e), (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q), (E4, w)],
    'INT': [(E4, s), (Fs4, s), (Gs4, s), (A4, s), (B4, s), (Cs5, s), (Ds5, s), (E5, s), (Ds5, s), (Cs5, s), (B4, s), (Gs4, s), (B4, q), (Fs5, s), (E5, s), (Ds5, s), (Cs5, s), (Ds5, s), (Cs5, s), (B4, s), (A4, s), (B4, s), (A4, s), (Gs4, s), (Fs4, s), (Ds5, q), (Gs5, s), (Fs5, s), (E5, s), (Ds5, s), (Cs5, s), (B4, s), (A4, s), (Gs4, s), (Fs4, s), (Gs4, s), (A4, s), (B4, s), (Cs5, e), (E5, e), (Gs5, e), (Fs5, e), (E5, e), (Ds5, e), (Cs5, s), (Ds5, s), (E5, s), (Fs5, s), (Gs5, dh), (None, q)]
}

parts_chords = {
    'V1': [(1,1,'AM7',2), (1,3,'G#m7',2), (2,1,'F#m7',2), (2,3,'B7',2), (3,1,'C#m9',4), (4,1,'C#m9',4)],
    'V2': [(1,1,'AM7',2), (1,3,'G#m7',2), (2,1,'F#m7',2), (2,3,'B7',2), (3,1,'E',4), (4,1,'E',4)],
    'PC': [(1,1,'A',2), (1,3,'B/A',2), (2,1,'G#m7',2), (2,3,'C#m7',2), (3,1,'A',2), (3,3,'B/A',2), (4,1,'G#m7(b5)',2), (4,3,'C#7',2)],
    'CH': [(1,1,'A',2), (1,3,'B/A',2), (2,1,'G#m7',2), (2,3,'C#m7',2), (3,1,'F#m7',2), (3,3,'F#/A#',2), (4,1,'B7sus4',4)],
    'O1': [(1,1,'AM7',2), (1,3,'G#m7',2), (2,1,'F#m7',2), (2,3,'B7',2), (3,1,'E',4), (4,1,'E',4)],
    'O2': [(1,1,'AM7',2), (1,3,'G#m7',2), (2,1,'F#m7',2), (2,3,'B7',2), (3,1,'E',4), (4,1,'E',4)],
    'INT': [(1,1,'AM7',2), (1,3,'G#m7',2), (2,1,'F#m7',2), (2,3,'B7',2), (3,1,'C#m9',4), (4,1,'C#m9',4)],
}

def get_chord(name, octave=3):
    O = octave * 12
    chords = {
        'AM7': [O+9, O+13, O+16, O+20], 'G#m7': [O+8, O+11, O+15, O+18],
        'F#m7': [O+6, O+9, O+13, O+16], 'B7': [O+11, O+15, O+18, O+21],
        'C#m9': [O+1, O+8, O+11, O+15], 'E': [O+4, O+8, O+11],
        'A': [O+9, O+13, O+16], 'B/A': [O+9, O+11, O+15, O+18],
        'C#m7': [O+1, O+4, O+8, O+11], 'G#m7(b5)': [O+8, O+11, O+14, O+18],
        'C#7': [O+1, O+5, O+8, O+11], 'F#/A#': [O+10, O+14, O+18],
        'B7sus4': [O+11, O+16, O+18, O+21],
    }
    return chords.get(name, [])

events = []

def add_drum(m, b, nv_pairs):
    ts = (m - 1) * 4 * q + (b - 1) * q
    for n, v in nv_pairs:
        events.append((ts, 'on', 9, n, v))
        events.append((ts + 0.1, 'off', 9, n, 0))

def add_drums_for_measures(start_m, count):
    BD_v = 75; SN_v = 65; CH_v = 50; CR_v = 80
    for m in range(start_m, start_m + count):
        if m == start_m:
            add_drum(m, 1, [(BD, BD_v), (CH, CH_v), (CR, CR_v)])
        else:
            add_drum(m, 1, [(BD, BD_v), (CH, CH_v)])
        add_drum(m, 1.5, [(CH, CH_v)])
        add_drum(m, 2, [(SN, SN_v), (CH, CH_v)])
        add_drum(m, 2.5, [(CH, CH_v)])
        add_drum(m, 3, [(BD, BD_v), (CH, CH_v)])
        add_drum(m, 3.5, [(BD, BD_v), (CH, CH_v)])
        add_drum(m, 4, [(SN, SN_v), (CH, CH_v)])
        add_drum(m, 4.5, [(CH, CH_v)])

current_measure = 1
song_structure = [
    # 1절
    'V1', 'V2', 'PC', 'CH', 'O1', 'O2',
    # 코러스 반복
    'CH', 'O1', 'O2',
    # 간주 (일렉기타)
    'INT',
    # 1절부터 다시
    'V1', 'V2', 'PC', 'CH', 'O1', 'O2'
]

for part in song_structure:
    ch_mel = 3 if part == 'INT' else 0
    mel_data = parts_melody.get(part, [])
    t_offset = (current_measure - 1) * 4 * q
    
    current_beat = 0.0
    for note, dur_beats in mel_data:
        t = t_offset + current_beat * q
        dur = dur_beats * q
        current_beat += dur_beats
        
        if note is not None:
            vel = 110 if part == 'INT' else 95
            events.append((t, 'on', ch_mel, note, vel))
            events.append((t + dur * 0.85, 'off', ch_mel, note, 0))

    chord_data = parts_chords.get(part, [])
    for m_idx, beat_offset, chord_name, dur_beats in chord_data:
        m = current_measure + m_idx - 1
        t = (m - 1) * 4 * q + (beat_offset - 1) * q
        
        c_notes = get_chord(chord_name, 3)
        if c_notes:
            b_note = c_notes[0] - 24
            events.append((t, 'on', 2, b_note, 100))
            events.append((t + dur_beats * q * 0.9, 'off', 2, b_note, 0))
            for n in c_notes:
                events.append((t, 'on', 1, n, 85))
                events.append((t + dur_beats * q * 0.9, 'off', 1, n, 0))
    
    add_drums_for_measures(current_measure, 4)
    current_measure += 4

events.sort(key=lambda x: x[0])

print("Playing original Violin arrangement...")
st = time.time()
for ev in events:
    et, etype, ch, arg1, arg2 = ev
    now = time.time() - st
    if et > now:
        time.sleep(et - now)
    
    if etype == 'on': note_on(ch, arg1, arg2)
    elif etype == 'off': note_off(ch, arg1)

time.sleep(2)
winmm.midiOutReset(hmidi)
winmm.midiOutClose(hmidi)
print("Done!")
