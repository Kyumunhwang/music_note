import winsound
import time

# 주파수 정의 (도레미파솔라시도)
notes = {
    'C4': 261, 'D4': 293, 'E4': 329, 'F4': 349,
    'G4': 392, 'A4': 440, 'B4': 493, 'C5': 523
}

# 반짝반짝 작은별 멜로디
melody = [
    ('C4', 500), ('C4', 500), ('G4', 500), ('G4', 500),
    ('A4', 500), ('A4', 500), ('G4', 1000),
    ('F4', 500), ('F4', 500), ('E4', 500), ('E4', 500),
    ('D4', 500), ('D4', 500), ('C4', 1000)
]

print('연주를 시작합니다: 반짝반짝 작은별')
for note, duration in melody:
    winsound.Beep(notes[note], duration)
    time.sleep(0.05)  # 음과 음 사이의 짧은 휴식
print('연주가 끝났습니다!')
