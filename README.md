# Phần mềm luyện gõ phím chuyên nghiệp

Phần mềm luyện gõ phím được phát triển bằng Python và PyQt6, cung cấp các tính năng luyện gõ 10 ngón, luyện gõ nhanh và trò chơi gõ phím với giao diện hiện đại và chuyên nghiệp.

## ✨ Tính năng chính

### 📚 Luyện gõ 10 ngón
- **Hàng phím cơ sở**: Luyện tập các phím cơ bản (asdfghjkl;)
- **Hàng phím trên**: Luyện tập các phím hàng trên (qwertyuiop)
- **Hàng phím dưới**: Luyện tập các phím hàng dưới (zxcvbnm,./)
- **Hàng phím số**: Luyện tập các phím số (1234567890)
- **Luyện từ không dấu**: Gõ từ tiếng Việt không dấu
- **Luyện từ có dấu**: Gõ từ tiếng Việt có dấu

### ⚡ Luyện gõ nhanh
- Văn bản tiếng Việt đa dạng
- Thống kê chi tiết về tốc độ và độ chính xác
- Theo dõi kỷ lục cá nhân
- Thời gian ước tính hoàn thành

### 🎮 Trò chơi gõ phím
- **Luyện gõ cổ điển**: Nhiều chế độ: Cơ bản, Thử thách tốc độ, Đua thời gian và Sinh tồn
- **Bắn máy bay**: Tiêu diệt phi thuyền địch bằng cách gõ từ chính xác
- **Bong bóng bay**: Bắn vỡ bong bóng chứa từ tiếng Việt bằng cách gõ đúng từ
- **Nhảy lên nào!**: Nhảy lên các thanh ngang bằng cách gõ đúng từ tiếng Việt

### 🎨 Giao diện hiện đại
- Thiết kế gradient đẹp mắt
- Hiệu ứng hover và animation
- Đánh dấu ký tự đang gõ (màu xanh)
- Đánh dấu ký tự gõ sai (màu đỏ)
- Responsive design

## 🚀 Cài đặt

### Yêu cầu hệ thống
- Python 3.8 trở lên
- Windows 10/11, macOS, hoặc Linux

### Cài đặt dependencies
```bash
pip install -r requirements.txt
```

### Chạy ứng dụng
```bash
python main.py
```

## 📖 Hướng dẫn sử dụng

### 1. Luyện gõ 10 ngón
1. Chọn **"📚 Luyện gõ 10 ngón"** từ menu chính
2. Chọn danh mục bài học phù hợp với trình độ
3. Chọn bài học cụ thể
4. Gõ chính xác văn bản được hiển thị
5. Theo dõi thống kê và tiến độ

### 2. Luyện gõ nhanh
1. Chọn **"⚡ Luyện gõ nhanh"** từ menu chính
2. Nhấn **"📄 Văn bản mới"** để tải văn bản
3. Gõ nhanh và chính xác
4. Nhấn Enter để kết thúc
5. Xem kết quả và cố gắng cải thiện

### 3. Trò chơi gõ phím
1. Chọn **"🎮 Trò chơi gõ phím"** từ menu chính
2. Chọn một trong các trò chơi:
   - **Luyện gõ cổ điển**: Gõ nhanh và chính xác trong thời gian quy định
   - **Bắn máy bay**: Gõ từ để bắn phi thuyền địch
   - **Bong bóng bay**: Gõ từ để bắn vỡ bong bóng
   - **Nhảy lên nào!**: Gõ từ để nhảy lên các thanh ngang

## 🎯 Mẹo luyện tập hiệu quả

### Tư thế ngồi
- Ngồi thẳng lưng, vai thả lỏng
- Cánh tay song song với sàn nhà
- Cổ tay không chạm vào bàn phím
- Chân đặt phẳng trên sàn

### Vị trí tay
- **Tay trái**: A (ngón út), S (ngón áp út), D (ngón giữa), F (ngón trỏ)
- **Tay phải**: J (ngón trỏ), K (ngón giữa), L (ngón áp út), ; (ngón út)
- **Ngón cái**: Space bar

### Kỹ thuật gõ
- Không nhìn xuống bàn phím
- Gõ bằng cảm giác, không cần nhìn
- Sử dụng đúng ngón tay cho từng phím
- Giữ nhịp độ đều đặn

### Luyện tập
- Luyện tập đều đặn mỗi ngày 15-30 phút
- Bắt đầu chậm, sau đó tăng tốc độ dần
- Tập trung vào độ chính xác trước, tốc độ sau
- Không nản lòng khi mắc lỗi

## 📊 Thống kê và đánh giá

### Tốc độ gõ (WPM - Words Per Minute)
- **0-20 WPM**: Người mới bắt đầu
- **21-40 WPM**: Trung bình
- **41-60 WPM**: Tốt
- **61-80 WPM**: Rất tốt
- **80+ WPM**: Xuất sắc

### Độ chính xác
- **95%+**: Xuất sắc
- **90-94%**: Tốt
- **80-89%**: Khá
- **<80%**: Cần cải thiện

## 🔧 Cấu trúc dự án

```
LuyenGoPhim/
├── main.py                 # File chính của ứng dụng
├── requirements.txt        # Dependencies
├── styles.py              # CSS styles
├── lesson_manager.py      # Quản lý bài học
├── typing_practice.py     # Luyện gõ 10 ngón
├── speed_typing.py        # Luyện gõ nhanh
├── typing_game.py         # Trò chơi gõ phím
├── data/
│   └── lessons.py         # Dữ liệu bài học
└── README.md              # Hướng dẫn sử dụng
```

## 🛠️ Phát triển

### Thêm bài học mới
Chỉnh sửa file `data/lessons.py` để thêm bài học mới:

```python
{
    "id": "lesson_id",
    "name": "Tên bài học",
    "text": "Văn bản luyện tập",
    "target_keys": ["các", "phím", "luyện", "tập"]
}
```

### Tùy chỉnh giao diện
Chỉnh sửa file `styles.py` để thay đổi màu sắc và style.

### Thêm tính năng mới
- Tạo module mới trong file riêng
- Import vào `main.py`
- Thêm vào menu chính

## 🐛 Báo lỗi và đóng góp

Nếu bạn gặp lỗi hoặc muốn đóng góp tính năng mới:

1. Tạo issue mô tả chi tiết lỗi
2. Fork repository
3. Tạo branch mới cho tính năng
4. Commit và push changes
5. Tạo pull request

## 📄 Giấy phép

Dự án này được phát hành dưới giấy phép MIT. Xem file LICENSE để biết thêm chi tiết.

## 👨‍💻 Tác giả

Phần mềm được phát triển bởi AI Assistant với mục đích hỗ trợ việc học gõ phím hiệu quả.

## 🙏 Lời cảm ơn

Cảm ơn tất cả những người đã đóng góp và sử dụng phần mềm này!

---

**Chúc bạn luyện tập vui vẻ và đạt được kết quả tốt! 🎉**
