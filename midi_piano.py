import ctypes
import time

winmm = ctypes.windll.winmm

# MIDI 출력 장치 열기 (0번 포트: 보통 Microsoft GS Wavetable Synth)
hmidi = ctypes.c_void_p()
winmm.midiOutOpen(ctypes.byref(hmidi), 0, 0, 0, 0)

def send_midi_message(msg):
    winmm.midiOutShortMsg(hmidi, msg)

def note_on(channel, note, velocity):
    # 0x90 = Note On
    msg = 0x90 | channel | (note << 8) | (velocity << 16)
    send_midi_message(msg)

def note_off(channel, note):
    # 0x80 = Note Off
    msg = 0x80 | channel | (note << 8) | (0 << 16)
    send_midi_message(msg)

def set_instrument(channel, program):
    # 0xC0 = Program Change (악기 변경)
    msg = 0xC0 | channel | (program << 8)
    send_midi_message(msg)

# 0번 채널 악기를 0번(Acoustic Grand Piano)으로 설정
set_instrument(0, 0)

# 도레미파솔라시도 (MIDI 노트 번호, C4 = 60)
notes = {
    'C4': 60, 'D4': 62, 'E4': 64, 'F4': 65,
    'G4': 67, 'A4': 69, 'B4': 71, 'C5': 72
}

melody = [
    ('C4', 500), ('C4', 500), ('G4', 500), ('G4', 500),
    ('A4', 500), ('A4', 500), ('G4', 1000),
    ('F4', 500), ('F4', 500), ('E4', 500), ('E4', 500),
    ('D4', 500), ('D4', 500), ('C4', 1000)
]

print("실제 피아노(MIDI) 소리로 연주를 시작합니다!")
for note, duration in melody:
    midi_note = notes[note]
    note_on(0, midi_note, 100) # 속도(볼륨) 100으로 건반 누름
    
    # 음표 길이의 90%만큼 소리 유지, 10%는 쉼표로 처리
    time.sleep(duration / 1000.0 * 0.9)
    
    note_off(0, midi_note) # 건반 뗌
    time.sleep(duration / 1000.0 * 0.1)

winmm.midiOutClose(hmidi)
print("연주가 끝났습니다!")
