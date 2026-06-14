import math
import wave
import struct
import winsound

# 주파수 정의 (도레미파솔라시도)
notes = {
    'C4': 261.63, 'D4': 293.66, 'E4': 329.63, 'F4': 349.23,
    'G4': 392.00, 'A4': 440.00, 'B4': 493.88, 'C5': 523.25
}

# 반짝반짝 작은별 멜로디 (음, 길이ms)
melody = [
    ('C4', 500), ('C4', 500), ('G4', 500), ('G4', 500),
    ('A4', 500), ('A4', 500), ('G4', 1000),
    ('F4', 500), ('F4', 500), ('E4', 500), ('E4', 500),
    ('D4', 500), ('D4', 500), ('C4', 1000)
]

def make_wav(filename, melody, notes, sample_rate=44100):
    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1) # 모노
        wav_file.setsampwidth(2) # 16-bit
        wav_file.setframerate(sample_rate)
        
        for note, duration_ms in melody:
            freq = notes[note]
            duration_s = duration_ms / 1000.0
            num_samples = int(sample_rate * duration_s)
            
            for i in range(num_samples):
                t = i / sample_rate
                
                # 파형 생성: 사인파(Sine wave) - 맑고 부드러운 소리 (플루트/오카리나 느낌)
                val = math.sin(2 * math.pi * freq * t)
                
                # 엔벨로프(Envelope): 음이 시작되고 끝날 때 '뚝' 끊기는 잡음을 막기 위해 페이드 인/아웃 적용
                fade_len = int(sample_rate * 0.05) # 50ms
                if i < fade_len:
                    val *= (i / fade_len)
                elif i > num_samples - fade_len:
                    val *= ((num_samples - i) / fade_len)
                elif i == num_samples - 1:
                    val = 0 # 마지막 샘플은 0
                
                # 볼륨 조절 및 16-bit 정수로 변환 후 패킹
                packed_val = struct.pack('<h', int(val * 16000))
                wav_file.writeframesraw(packed_val)

wav_filename = "smooth_melody.wav"
print("맑은 사인파(Sine Wave) 오디오 파일을 생성 중입니다...")
make_wav(wav_filename, melody, notes)

print("생성 완료! 부드러운 음색으로 재생합니다.")
# 저장된 wav 파일을 재생
winsound.PlaySound(wav_filename, winsound.SND_FILENAME)
