import pygame
import numpy as np
import os
import wave

def create_background_music():
    """Tạo nhạc nền ambient đơn giản cho game"""
    
    # Tạo thư mục sounds nếu chưa có
    if not os.path.exists('sounds'):
        os.makedirs('sounds')
    
    # Tham số
    sample_rate = 22050
    duration = 60  # 60 giây nhạc nền
    
    def save_as_wav(filename, audio_data, sample_rate):
        """Save audio data as WAV file"""
        # Convert to 16-bit PCM
        audio_pcm = (audio_data * 32767).astype(np.int16)
        
        # Save as stereo
        with wave.open(filename, 'w') as wav_file:
            wav_file.setnchannels(2)  # Stereo
            wav_file.setsampwidth(2)  # 16-bit
            wav_file.setframerate(sample_rate)
            
            # Interleave stereo channels
            stereo_data = np.zeros(len(audio_pcm) * 2, dtype=np.int16)
            stereo_data[0::2] = audio_pcm  # Left channel
            stereo_data[1::2] = audio_pcm  # Right channel
            
            wav_file.writeframes(stereo_data.tobytes())
    
    # Tham số
    sample_rate = 22050
    duration = 60  # 60 giây nhạc nền
    
    # Tạo nhạc nền ambient space
    def create_ambient_space():
        """Tạo âm thanh không gian ambient"""
        # Base drone tần số thấp
        t = np.linspace(0, duration, int(sample_rate * duration))
        
        # Multiple layers of ambient sound
        # Deep space drone
        drone1 = 0.15 * np.sin(2 * np.pi * 80 * t) * np.exp(-0.1 * np.sin(0.1 * t))
        drone2 = 0.10 * np.sin(2 * np.pi * 120 * t) * np.exp(-0.05 * np.sin(0.08 * t))
        
        # Mysterious high frequency sparkles
        sparkles = 0.05 * np.sin(2 * np.pi * 800 * t) * np.exp(-2 * np.sin(0.3 * t) ** 2)
        sparkles += 0.03 * np.sin(2 * np.pi * 1200 * t) * np.exp(-1.5 * np.sin(0.25 * t) ** 2)
        
        # Slow wave modulation
        wave_mod = 0.08 * np.sin(2 * np.pi * 0.05 * t) * np.sin(2 * np.pi * 200 * t)
        
        # Combine all layers
        ambient = drone1 + drone2 + sparkles + wave_mod
        
        # Add some gentle reverb effect
        reverb = np.convolve(ambient, np.exp(-np.linspace(0, 3, int(sample_rate * 0.3))), mode='same')
        ambient = 0.7 * ambient + 0.3 * reverb
        
        # Fade in and out
        fade_duration = int(sample_rate * 3)  # 3 second fade
        ambient[:fade_duration] *= np.linspace(0, 1, fade_duration)
        ambient[-fade_duration:] *= np.linspace(1, 0, fade_duration)
        
        # Normalize
        ambient = ambient / np.max(np.abs(ambient)) * 0.4  # Keep volume moderate
        
        return ambient
    
    # Tạo nhạc nền menu
    def create_menu_music():
        """Tạo nhạc nền cho menu - nhẹ nhàng hơn"""
        t = np.linspace(0, 30, int(sample_rate * 30))  # 30 giây
        
        # Gentle melody
        melody_freq = [220, 246.94, 261.63, 293.66, 329.63]  # A, B, C, D, E
        melody = np.zeros_like(t)
        
        note_duration = len(t) // len(melody_freq)
        for i, freq in enumerate(melody_freq):
            start = i * note_duration
            end = min((i + 1) * note_duration, len(t))
            note_t = t[start:end] - t[start]
            note = 0.2 * np.sin(2 * np.pi * freq * note_t) * np.exp(-note_t * 2)
            melody[start:end] = note
        
        # Soft background harmony
        harmony = 0.1 * np.sin(2 * np.pi * 110 * t)  # Low A
        harmony += 0.08 * np.sin(2 * np.pi * 165 * t)  # E
        
        music = melody + harmony
        
        # Normalize
        music = music / np.max(np.abs(music)) * 0.3
        
        return music
    
    print("Tạo nhạc nền space ambient...")
    ambient = create_ambient_space()
    save_as_wav('sounds/background_space.wav', ambient, sample_rate)
    print("✓ Đã tạo sounds/background_space.wav")
    
    print("Tạo nhạc nền menu...")
    menu = create_menu_music()
    save_as_wav('sounds/background_menu.wav', menu, sample_rate)
    print("✓ Đã tạo sounds/background_menu.wav")
    
    print("Hoàn thành tạo nhạc nền!")

if __name__ == "__main__":
    create_background_music()