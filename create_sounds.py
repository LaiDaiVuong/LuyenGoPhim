#!/usr/bin/env python3
"""
Script để tạo các file âm thanh chân thực cho game - phiên bản đơn giản
"""

import pygame
import numpy as np
import os
import wave as wave_module

def create_simple_sound_file(filename, frequency, duration, wave_type='sine', volume=0.5):
    """Tạo file âm thanh đơn giản"""
    # Khởi tạo pygame mixer
    pygame.mixer.pre_init(frequency=22050, size=-16, channels=1, buffer=512)
    pygame.mixer.init()
    
    # Tính toán số samples
    sample_rate = 22050
    frames = int(duration * sample_rate)
    
    # Tạo mảng âm thanh
    arr = []
    
    for i in range(frames):
        time = float(i) / sample_rate
        
        if wave_type == 'sine':
            # Sóng sine cơ bản
            wave = np.sin(2 * np.pi * frequency * time)
        elif wave_type == 'explosion':
            # Âm thanh nổ - nhiều tần số với noise
            wave = (np.sin(2 * np.pi * frequency * time) * 
                   np.exp(-time * 3) +  # Giảm dần
                   (np.random.random() - 0.5) * 0.3 * np.exp(-time * 2))  # Noise
        elif wave_type == 'laser':
            # Âm thanh laser - tần số tăng dần
            current_freq = frequency + (frequency * 2 * time / duration)
            wave = np.sin(2 * np.pi * current_freq * time) * np.exp(-time * 2)
        elif wave_type == 'boss_appear':
            # Âm thanh boss xuất hiện - bass sâu với hiệu ứng
            wave = (np.sin(2 * np.pi * frequency * time) + 
                   np.sin(2 * np.pi * frequency * 0.5 * time) * 0.5 +
                   np.sin(2 * np.pi * frequency * 1.5 * time) * 0.3)
        elif wave_type == 'victory':
            # Âm thanh chiến thắng - melody vui
            wave = (np.sin(2 * np.pi * frequency * time) +
                   np.sin(2 * np.pi * frequency * 1.25 * time) * 0.7 +
                   np.sin(2 * np.pi * frequency * 1.5 * time) * 0.5)
        elif wave_type == 'game_over':
            # Âm thanh game over - xuống tone
            current_freq = frequency * (1 - time / duration * 0.5)
            wave = np.sin(2 * np.pi * current_freq * time) * (1 - time / duration)
        else:
            wave = np.sin(2 * np.pi * frequency * time)
        
        # Áp dụng envelope để tránh click
        if i < sample_rate * 0.01:  # Fade in
            wave *= i / (sample_rate * 0.01)
        elif i > frames - sample_rate * 0.01:  # Fade out
            wave *= (frames - i) / (sample_rate * 0.01)
            
        # Điều chỉnh âm lượng và thêm vào array
        wave *= volume * 32767
        # Giới hạn giá trị để tránh overflow
        wave = max(-32767, min(32767, wave))
        arr.append(int(wave))
    
    # Lưu file WAV bằng wave module
    with wave_module.open(filename, 'wb') as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 16-bit
        wav_file.setframerate(sample_rate)
        
        # Chuyển đổi thành bytes
        wav_data = b''
        for sample in arr:
            # Chuyển int16 thành bytes
            wav_data += sample.to_bytes(2, byteorder='little', signed=True)
        
        wav_file.writeframes(wav_data)
    
    pygame.mixer.quit()
    print(f"Đã tạo: {filename}")

def main():
    """Tạo tất cả các file âm thanh cần thiết"""
    sounds_dir = "sounds"
    os.makedirs(sounds_dir, exist_ok=True)
    
    print("Tạo các file âm thanh...")
    
    # Âm thanh bắn đạn/gõ phím
    create_simple_sound_file(f"{sounds_dir}/key_press.wav", 800, 0.1, 'laser', 0.3)
    
    # Âm thanh enemy nổ
    create_simple_sound_file(f"{sounds_dir}/enemy_explosion.wav", 400, 0.3, 'explosion', 0.6)
    
    # Âm thanh boss nổ
    create_simple_sound_file(f"{sounds_dir}/boss_explosion.wav", 200, 0.8, 'explosion', 0.8)
    
    # Âm thanh boss xuất hiện
    create_simple_sound_file(f"{sounds_dir}/boss_appear.wav", 150, 0.5, 'boss_appear', 0.7)
    
    # Âm thanh boss bị damage
    create_simple_sound_file(f"{sounds_dir}/boss_damage.wav", 300, 0.2, 'explosion', 0.4)
    
    # Âm thanh chiến thắng
    create_simple_sound_file(f"{sounds_dir}/victory.wav", 600, 1.0, 'victory', 0.7)
    
    # Âm thanh game over
    create_simple_sound_file(f"{sounds_dir}/game_over.wav", 200, 1.5, 'game_over', 0.6)
    
    print("Hoàn thành! Tất cả file âm thanh đã được tạo trong thư mục 'sounds/'")

if __name__ == "__main__":
    main()