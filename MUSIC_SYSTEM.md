# Hệ thống Nhạc Nền LuyenGoPhim

## Tổng quan
Hệ thống nhạc nền đã được tích hợp hoàn chỉnh vào game sử dụng file MP3 có sẵn:

### Files nhạc được sử dụng:
- `sounds/backgrond.mp3` - Nhạc nền chung cho cả menu và game (lặp lại vô hạn) 

### Đặc tính nhạc:
- **Menu & Game Music**: Sử dụng chung file `backgrond.mp3` - nhạc nền thống nhất cho toàn bộ game

## Chức năng chính

### 1. Quản lý nhạc nền:
```python
def load_background_music(self):
    """Load các file nhạc nền"""
    
def play_background_music(self, music_type):
    """Phát nhạc nền theo loại ('menu' hoặc 'game')"""
    
def stop_background_music(self):
    """Dừng nhạc nền hiện tại"""
```

### 2. Chuyển đổi nhạc tự động:

#### Bắt đầu game:
- Khi chọn độ khó → Bắt đầu phát nhạc nền
- Khi replay từ pause menu → Tiếp tục phát nhạc nền
- Khi replay từ game over → Tiếp tục phát nhạc nền

#### Quay về menu:
- Khi pause → main menu → Dừng nhạc nền (menu yên tĩnh)
- Khi game over → difficulty → Dừng nhạc nền (menu yên tĩnh)

#### Dừng nhạc:
- Khi game over (collision/reached bottom) → Dừng nhạc
- Khi victory → Dừng nhạc
- Cho phép âm thanh hiệu ứng được nghe rõ

### 3. Tích hợp với game states:

| Trạng thái | Hành động | Nhạc nền |
|------------|-----------|----------|
| Khởi động game | `__init__()` | Không có nhạc (menu yên tĩnh) |
| Chọn độ khó | Click difficulty button | Bắt đầu phát nhạc nền |
| Pause game | ESC key | Nhạc nền tiếp tục |
| Resume game | Continue button | Nhạc nền tiếp tục |
| Replay from pause | Replay button | Nhạc nền tiếp tục |
| Replay from game over | Replay button | Nhạc nền tiếp tục |
| Game over | Collision/Bottom | Dừng nhạc |
| Victory | Boss defeated | Dừng nhạc |
| Back to menu | Main menu buttons | Dừng nhạc (menu yên tĩnh) |

## Cài đặt âm thanh

### Volume levels:
- Background music (MP3): Volume 0.3 (30%)
- Sound effects: Volume 0.6-1.0 (60-100%)

### Audio format:
- Background music: MP3 format (supports longer duration, smaller file size)
- Sound effects: WAV format (low latency, instant playback)

## Tương thích
- Requires: `pygame` for audio playback
- Cross-platform: Windows/Linux/Mac
- Memory efficient: 60s game music, 30s menu music
- Seamless looping: `-1` parameter for infinite repeat

## Cách sử dụng
Hệ thống hoạt động theo nguyên tắc "menu yên tĩnh, game có nhạc":
1. Menu chính: Không có nhạc nền (yên tĩnh, tập trung)
2. Bắt đầu game: Nhạc nền tự động phát khi chọn độ khó
3. Trong game: Nhạc tiếp tục kể cả khi pause
4. Kết thúc game: Nhạc dừng để nghe sound effects rõ ràng
5. Quay về menu: Trở lại trạng thái yên tĩnh

Thiết kế này tạo sự tương phản rõ ràng giữa menu (tĩnh lặng, tập trung) và gameplay (sôi động, có nhạc nền)!