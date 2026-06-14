import ctypes
import time

winmm = ctypes.windll.winmm
hmidi = ctypes.c_void_p()
winmm.midiOutOpen(ctypes.byref(hmidi), 0, 0, 0, 0)

def send_midi(msg): winmm.midiOutShortMsg(hmidi, msg)
def note_on(n, v=100): send_midi(0x90 | (n << 8) | (v << 16))
def note_off(n): send_midi(0x80 | (n << 8))

# 피아노 음색 (0)
send_midi(0xC0 | (0 << 8))

# E Major 스케일 노트
E4 = 64; Fs4 = 66; Gs4 = 68; A4 = 69; B4 = 71; Cs4 = 61; Ds4 = 63; C5 = 72; Cs5 = 73

bpm = 100
beat = 60000 / bpm
e = beat / 2 # 8분음표
q = beat     # 4분음표
h = beat * 2 # 2분음표
dh = beat * 3 # 점2분음표
w = beat * 4 # 온음표

# 너는 꽃이야 - 전체 멜로디 (1~24마디)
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
    # 7마디: 얀 미 소 - - -
    (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q),
    # 8마디: (소) - - (쉼표)
    (E4, dh), (None, q),

    # 9마디: 하 나 님 께 서 (쉼표) 너
    (E4, e), (E4, e), (E4, e), (E4, e), (Fs4, q), (None, e), (Gs4, e),
    # 10마디: 무 기 쁘 시 대 - (쉼표)
    (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e + q), (None, e),
    
    # 11마디: 하 나 님 께 서 (쉼표) 너
    (E4, e), (E4, e), (E4, e), (E4, e), (Fs4, q), (None, e), (Gs4, e),
    # 12마디: 무 좋 으 시 대 - (쉼표)
    (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (Cs5, e + q), (None, e),
    
    # 13마디: 나 의 손 을 잡 고 너
    (E4, e), (E4, e), (E4, e), (E4, e), (Fs4, q), (Fs4, e), (Gs4, e),
    # 14마디: 의 손 을 잡 고 함 께
    (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, q), (E4, e), (E4, e),
    # 15마디: (쉼표) 걷 고 싶 으 시
    (None, e), (Fs4, e), (Fs4, e), (Fs4, e), (Fs4, q), (Fs4, q),
    # 16마디: 대 - - (쉼표) 너
    (B4, dh), (None, e), (E4, e),
    
    # 17마디: (는) 꽃 이 야 햇 살 이 야
    (None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e),
    # 18마디: 그 저 - (쉼표) 반 짝 반
    (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e),
    # 19마디: 짝 빛 나 는 별 이
    (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q),
    # 20마디: 야 - (쉼표) 너
    (E4, h), (None, q), (None, e), (E4, e),
    
    # 21마디: (는) 꽃 이 야 햇 살 이 야
    (None, e), (Gs4, e), (Gs4, e), (A4, e), (Gs4, e), (Fs4, e), (E4, e), (Ds4, e),
    # 22마디: 매 일 - (쉼표) 매 일 예
    (Cs4, e), (E4, e + q), (None, e), (E4, e), (Fs4, e), (Gs4, e),
    # 23마디: 쁜 너 야 - - -
    (A4, e), (Gs4, e), (Fs4, e), (E4, e), (E4, q), (Ds4, q),
    # 24마디: (야) - - - (끝)
    (E4, w)
]

print("전체 악보 연주를 시작합니다! (약 1분 소요)")
for note, dur in melody:
    if note is not None:
        note_on(note, 95)
        # 음표 길이의 85% 동안 소리를 유지하여 자연스러운 연주 느낌 부여
        time.sleep(dur / 1000.0 * 0.85)
        note_off(note)
        time.sleep(dur / 1000.0 * 0.15)
    else:
        time.sleep(dur / 1000.0)

winmm.midiOutClose(hmidi)
print("전곡 연주가 끝났습니다!")
