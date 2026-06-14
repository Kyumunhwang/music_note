import ctypes
import time

winmm = ctypes.windll.winmm
hmidi = ctypes.c_void_p()
winmm.midiOutOpen(ctypes.byref(hmidi), 0, 0, 0, 0)

def send_midi(msg): winmm.midiOutShortMsg(hmidi, msg)
def note_on(n, v=100): send_midi(0x90 | (n << 8) | (v << 16))
def note_off(n): send_midi(0x80 | (n << 8))

# 0번: 어쿠스틱 그랜드 피아노
send_midi(0xC0 | (0 << 8))

# E Major 스케일 노트 (F#, C#, G#, D#)
E4 = 64; Fs4 = 66; Gs4 = 68; A4 = 69; B4 = 71; Cs4 = 61; Ds4 = 63; C5 = 72; Cs5 = 73

bpm = 100
beat = 60000 / bpm
e = beat / 2 # 8분음표
q = beat     # 4분음표
h = beat * 2 # 2분음표
dh = beat * 3 # 점2분음표

# 악보 첫 두 줄 멜로디 (가만히 바라만 보아도 ~ 너의 하얀 미소)
melody = [
    # 1마디: (쉼표) 가 만 히 바 라 만 보
    (None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e),
    # 2마디: 아 도 - (쉼표) 너 무 예
    (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e),
    # 3마디: 뻐 웃 음 이 나 -
    (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q),
    # 4마디: (나) - (쉼표)
    (E4, h), (None, h),
    
    # 5마디: (쉼표) 세 상 에 서 가 장 소
    (None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e),
    # 6마디: 중 한 - (쉼표) 너 의 하
    (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e),
    # 7마디: 얀 미 소 - (이음줄) -
    (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q),
    # 8마디: (소) - - (쉼표)
    (E4, dh), (None, q),
]

print("악보 인식 완료: '너는 꽃이야' (이시몬 작사/작곡)")
print("첫 번째 단락 연주를 시작합니다...")
for note, dur in melody:
    if note is not None:
        note_on(note, 90)
        time.sleep(dur / 1000.0 * 0.85)
        note_off(note)
        time.sleep(dur / 1000.0 * 0.15)
    else:
        time.sleep(dur / 1000.0)

winmm.midiOutClose(hmidi)
print("연주가 끝났습니다!")
