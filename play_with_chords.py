import ctypes
import time

winmm = ctypes.windll.winmm
hmidi = ctypes.c_void_p()
winmm.midiOutOpen(ctypes.byref(hmidi), 0, 0, 0, 0)

def send_midi(msg): winmm.midiOutShortMsg(hmidi, msg)
def note_on(channel, n, v=100): send_midi(0x90 | channel | (n << 8) | (v << 16))
def note_off(channel, n): send_midi(0x80 | channel | (n << 8))

# 채널 설정: 0번은 멜로디(피아노), 1번은 반주(피아노)
send_midi(0xC0 | 0 | (0 << 8))
send_midi(0xC0 | 1 | (0 << 8))

E4=64; Fs4=66; Gs4=68; A4=69; B4=71; Cs4=61; Ds4=63; C5=72; Cs5=73

bpm = 100
beat = 60 / bpm # 초 단위
e = beat / 2
q = beat
h = beat * 2
dh = beat * 3
w = beat * 4

# 멜로디 데이터
melody_data = [
    (None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e),
    (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e),
    (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q),
    (E4, h), (None, h),
    
    (None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e),
    (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e),
    (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q),
    (E4, dh), (None, q),

    (E4, e), (E4, e), (E4, e), (E4, e), (Fs4, q), (None, e), (Gs4, e),
    (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e + q), (None, e),
    
    (E4, e), (E4, e), (E4, e), (E4, e), (Fs4, q), (None, e), (Gs4, e),
    (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (Cs5, e + q), (None, e),
    
    (E4, e), (E4, e), (E4, e), (E4, e), (Fs4, q), (Fs4, e), (Gs4, e),
    (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, q), (E4, e), (E4, e),
    (None, e), (Fs4, e), (Fs4, e), (Fs4, e), (Fs4, q), (Fs4, q),
    (B4, dh), (None, e), (E4, e),
    
    (None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e),
    (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e),
    (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q),
    (E4, h), (None, q), (None, e), (E4, e),
    
    (None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e),
    (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e),
    (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q),
    (E4, w)
]

events = []

# 멜로디 이벤트 생성
t = 0.0
for note, dur in melody_data:
    if note is not None:
        events.append((t, 'on', 0, note, 90))
        events.append((t + dur * 0.85, 'off', 0, note, 0))
    t += dur

# 코드 이벤트 생성 함수
def get_chord(name, octave=3):
    O = octave * 12
    chords = {
        'AM7': [O+9, O+13, O+16, O+20],
        'G#m7': [O+8, O+11, O+15, O+18],
        'F#m7': [O+6, O+9, O+13, O+16],
        'B7': [O+11, O+15, O+18, O+21],
        'C#m9': [O+1, O+8, O+11, O+15],
        'E': [O+4, O+8, O+11],
        'A': [O+9, O+13, O+16],
        'B/A': [O+9, O+11, O+15, O+18],
        'C#m7': [O+1, O+4, O+8, O+11],
        'G#m7(b5)': [O+8, O+11, O+14, O+18],
        'C#7': [O+1, O+5, O+8, O+11],
        'F#/A#': [O+10, O+14, O+18],
        'B7sus4': [O+11, O+16, O+18, O+21],
    }
    return chords.get(name, [])

def add_chord(measure, beat_idx, name, dur_beats):
    t_start = (measure - 1) * 4 * q + (beat_idx - 1) * q
    t_dur = dur_beats * q
    notes = get_chord(name, octave=3) # 3옥타브 베이스 위주
    for i, n in enumerate(notes):
        # 코드를 동시에 치면 너무 기계적이므로 약간씩 시간차를 둠 (아르페지오 느낌)
        events.append((t_start + i * 0.02, 'on', 1, n, 55))
        events.append((t_start + t_dur * 0.95, 'off', 1, n, 0))

# 악보에 적힌 코드 진행 추가
# 1~4마디
add_chord(1, 1, 'AM7', 2); add_chord(1, 3, 'G#m7', 2)
add_chord(2, 1, 'F#m7', 2); add_chord(2, 3, 'B7', 2)
add_chord(3, 1, 'C#m9', 4)

# 5~8마디
add_chord(5, 1, 'AM7', 2); add_chord(5, 3, 'G#m7', 2)
add_chord(6, 1, 'F#m7', 2); add_chord(6, 3, 'B7', 2)
add_chord(7, 1, 'E', 4)
add_chord(8, 1, 'E', 4)

# 9~12마디
add_chord(9, 1, 'A', 2); add_chord(9, 3, 'B/A', 2)
add_chord(10, 1, 'G#m7', 2); add_chord(10, 3, 'C#m7', 2)
add_chord(11, 1, 'A', 2); add_chord(11, 3, 'B/A', 2)
add_chord(12, 1, 'G#m7(b5)', 2); add_chord(12, 3, 'C#7', 2)

# 13~16마디
add_chord(13, 1, 'A', 2); add_chord(13, 3, 'B/A', 2)
add_chord(14, 1, 'G#m7', 2); add_chord(14, 3, 'C#m7', 2)
add_chord(15, 1, 'F#m7', 2); add_chord(15, 3, 'F#/A#', 2)
add_chord(16, 1, 'B7sus4', 4)

# 17~20마디
add_chord(17, 1, 'AM7', 2); add_chord(17, 3, 'G#m7', 2)
add_chord(18, 1, 'F#m7', 2); add_chord(18, 3, 'B7', 2)
add_chord(19, 1, 'E', 4)
add_chord(20, 1, 'E', 4)

# 21~24마디
add_chord(21, 1, 'AM7', 2); add_chord(21, 3, 'G#m7', 2)
add_chord(22, 1, 'F#m7', 2); add_chord(22, 3, 'B7', 2)
add_chord(23, 1, 'E', 4)
add_chord(24, 1, 'E', 4)

# 이벤트를 시간 순으로 정렬 (시퀀서 로직)
events.sort(key=lambda x: x[0])

print("멜로디와 코드 반주를 함께 연주합니다! (약 1분 소요)")
start_time = time.time()
for ev in events:
    ev_time, ev_type, channel, note, velocity = ev
    
    # 해당 이벤트 시간이 될 때까지 대기
    now = time.time() - start_time
    if ev_time > now:
        time.sleep(ev_time - now)
        
    if ev_type == 'on':
        note_on(channel, note, velocity)
    else:
        note_off(channel, note)

# 모든 음 끄기
for i in range(128):
    note_off(0, i)
    note_off(1, i)

winmm.midiOutClose(hmidi)
print("반주가 포함된 연주가 끝났습니다!")
