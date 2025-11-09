# 🎮 Hướng dẫn chơi trò chơi Nhảy lên nào!

## Cách chạy game:

### Phương pháp 1: Chạy trực tiếp
```bash
python jump_typing_game.py
```

### Phương pháp 2: Sử dụng file batch (Windows)
```bash
run_jump_game.bat
```

## 🎯 Luật chơi:

1. **Nhân vật**: Nhân vật màu cam đứng trên thanh nâu cơ sở
2. **Thanh rơi**: Các thanh có từ tiếng Việt không dấu sẽ rơi xuống từ trên
3. **Gõ phím**: Gõ đúng từ trên thanh để thanh chuyển màu xanh và nhảy lên
4. **Mục tiêu**: Nhảy càng cao càng tốt, tránh để thanh rơi hết màn hình
5. **Game Over**: Khi thanh có từ rơi hết màn hình mà chưa gõ xong

## 🎨 Màu sắc:
- 🟫 **Thanh cơ sở**: Nâu (không di chuyển)
- 🟠 **Thanh đang gõ**: Cam (chưa hoàn thành)
- 🟢 **Thanh hoàn thành**: Xanh (đã gõ đúng)
- 🔵 **Nhân vật**: Cam đỏ

## ⌨️ Điều khiển:
- **Bắt đầu**: Nhấn nút "🎮 Bắt đầu"
- **Tạm dừng**: Nhấn nút "⏸️ Tạm dừng"
- **Gõ phím**: Gõ các từ xuất hiện trên thanh
- **Thoát fullscreen**: Nhấn phím **Escape**

## 📊 Điểm số:
- Điểm = Tổng độ dài các từ đã gõ đúng
- Từ càng dài = Điểm càng cao

## 🔧 Thông tin kỹ thuật:
- **Words loaded**: 49 từ tiếng Việt không dấu có nghĩa
- **Frame rate**: ~60 FPS
- **Platform spawn**: Mỗi 3 giây, ở trên cùng màn hình
- **Auto-remove**: Thanh tự động biến mất sau khi rơi hết màn hình
- **Display mode**: Fullscreen (có thể thoát bằng Escape)
- **Typing range**: 100px tolerance cho việc gõ từ

## 🆕 Tính năng mới:
- ✅ **Fullscreen mode**: Game chạy toàn màn hình
- ✅ **Từ tiếng Việt**: Chỉ sử dụng từ tiếng Việt không dấu có nghĩa
- ✅ **Focus cải thiện**: Đảm bảo có thể gõ phím trong fullscreen
- ✅ **Thoát nhanh**: Nhấn Escape để thoát fullscreen
- ✅ **Platform positioning**: Thanh spawn ở trên cùng màn hình
- ✅ **Collision detection**: Cải thiện logic va chạm và typing range

Chúc bạn chơi vui! 🎉