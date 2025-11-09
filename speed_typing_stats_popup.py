#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Popup thống kê cho luyện gõ nhanh với thiết kế đẹp
"""

from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QFrame, QGridLayout)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont


class SpeedTypingStatsPopup(QDialog):
    """Popup hiển thị thống kê luyện gõ nhanh"""
    
    new_text_requested = pyqtSignal()  # Signal yêu cầu văn bản mới
    retry_requested = pyqtSignal()     # Signal yêu cầu thử lại
    
    def __init__(self, accuracy, wpm, time_taken, errors, parent=None):
        super().__init__(parent)
        self.accuracy = accuracy
        self.wpm = wpm
        self.time_taken = time_taken
        self.errors = errors
        
        self.setWindowTitle("🎉 Hoàn thành!")
        self.setFixedSize(500, 480)  # Tăng chiều cao từ 400 lên 480
        self.setModal(True)
        
        # Thiết lập icon cho popup
        from PyQt5.QtGui import QIcon
        self.setWindowIcon(QIcon("icon.ico"))
        
        # Đặt popup ở chính giữa màn hình
        self.center_on_screen()
        
        self.setup_ui()
        self.setup_styles()
        
    
    
    def keyPressEvent(self, event):
        """Xử lý sự kiện nhấn phím"""
        from PyQt5.QtCore import Qt
        if event.key() == Qt.Key_Escape:
            self.on_new_text()  # Esc = Bài tiếp
        elif event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
            self.on_retry()  # Enter = Thử lại
        else:
            super().keyPressEvent(event)
        
    def center_on_screen(self):
        """Đặt popup ở chính giữa màn hình"""
        from PyQt5.QtWidgets import QDesktopWidget
        screen = QDesktopWidget().screenGeometry()
        popup_size = self.geometry()
        x = (screen.width() - popup_size.width()) // 2
        y = (screen.height() - popup_size.height()) // 2
        self.move(x, y)
        
    def setup_ui(self):
        """Thiết lập giao diện"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)  # Giảm padding từ 20 xuống 15
        layout.setSpacing(15)  # Giảm spacing từ 20 xuống 15
        
        # Header
        self.create_header(layout)
        
        # Thống kê chi tiết
        self.create_stats_section(layout)
        
        # Đánh giá kết quả
        self.create_rating_section(layout)
        
        # Nút điều khiển
        self.create_control_buttons(layout)
        
    def create_header(self, layout):
        """Tạo header với biểu tượng và tiêu đề"""
        header_frame = QFrame()
        header_frame.setObjectName("popupHeader")
        header_layout = QVBoxLayout(header_frame)
        header_layout.setAlignment(Qt.AlignCenter)
        header_layout.setContentsMargins(10, 10, 10, 10)  # Giảm padding header
        header_layout.setSpacing(5)  # Giảm spacing trong header
        
        # Biểu tượng
        icon_label = QLabel("⚡")
        icon_label.setObjectName("popupIcon")
        icon_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(icon_label)
        
        # Tiêu đề
        title_label = QLabel("Luyện gõ nhanh hoàn thành!")
        title_label.setObjectName("popupTitle")
        title_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(title_label)
        
        layout.addWidget(header_frame)
        
    def create_stats_section(self, layout):
        """Tạo phần thống kê chi tiết"""
        stats_frame = QFrame()
        stats_frame.setObjectName("popupStats")
        stats_layout = QGridLayout(stats_frame)
        stats_layout.setSpacing(12)  # Giảm spacing từ 15 xuống 12
        stats_layout.setContentsMargins(15, 15, 15, 15)  # Thêm padding cho stats frame
        
        # Tốc độ gõ
        wpm_label = QLabel("Tốc độ gõ:")
        wpm_label.setObjectName("statLabel")
        wpm_value = QLabel(f"{self.wpm} từ/phút")
        wpm_value.setObjectName("statValue")
        stats_layout.addWidget(wpm_label, 0, 0)
        stats_layout.addWidget(wpm_value, 0, 1)
        
        # Độ chính xác
        acc_label = QLabel("Độ chính xác:")
        acc_label.setObjectName("statLabel")
        acc_value = QLabel(f"{self.accuracy:.1f}%")
        acc_value.setObjectName("statValue")
        stats_layout.addWidget(acc_label, 1, 0)
        stats_layout.addWidget(acc_value, 1, 1)
        
        # Thời gian
        time_label = QLabel("Thời gian:")
        time_label.setObjectName("statLabel")
        
        if self.time_taken >= 60:
            minutes = int(self.time_taken // 60)
            seconds = int(self.time_taken % 60)
            time_str = f"{minutes}:{seconds:02d}"
        else:
            time_str = f"{self.time_taken:.1f}s"
            
        time_value = QLabel(time_str)
        time_value.setObjectName("statValue")
        stats_layout.addWidget(time_label, 2, 0)
        stats_layout.addWidget(time_value, 2, 1)
        
        # Số lỗi
        error_label = QLabel("Số lỗi:")
        error_label.setObjectName("statLabel")
        error_value = QLabel(str(self.errors))
        error_value.setObjectName("statValue")
        stats_layout.addWidget(error_label, 3, 0)
        stats_layout.addWidget(error_value, 3, 1)
        
        # Căn chỉnh cột
        stats_layout.setColumnStretch(0, 1)
        stats_layout.setColumnStretch(1, 1)
        
        layout.addWidget(stats_frame)
        
    def create_rating_section(self, layout):
        """Tạo phần đánh giá kết quả"""
        rating_frame = QFrame()
        rating_frame.setObjectName("popupRating")
        rating_layout = QVBoxLayout(rating_frame)
        rating_layout.setAlignment(Qt.AlignCenter)
        rating_layout.setSpacing(8)  # Giảm spacing từ 10 xuống 8
        rating_layout.setContentsMargins(12, 12, 12, 12)  # Thêm padding cho rating frame
        
        # Đánh giá kết quả
        rating_text, encouragement = self.get_rating_text()
        
        rating_label = QLabel(rating_text)
        rating_label.setObjectName("popupRatingText")
        rating_label.setAlignment(Qt.AlignCenter)
        rating_layout.addWidget(rating_label)
        
        encouragement_label = QLabel(encouragement)
        encouragement_label.setObjectName("popupEncouragement")
        encouragement_label.setAlignment(Qt.AlignCenter)
        encouragement_label.setWordWrap(True)
        rating_layout.addWidget(encouragement_label)
        
        layout.addWidget(rating_frame)
        
    def get_rating_text(self):
        """Lấy text đánh giá dựa trên kết quả"""
        if self.wpm >= 60 and self.accuracy >= 95:
            return "🏆 XUẤT SẮC!", "Tốc độ và độ chính xác đều rất tuyệt vời!\nBạn đã thành thạo luyện gõ nhanh!"
        elif self.wpm >= 40 and self.accuracy >= 90:
            return "⭐ TỐT LẮM!", "Kết quả rất khả quan!\nTiếp tục luyện tập để đạt mức xuất sắc!"
        elif self.wpm >= 25 and self.accuracy >= 80:
            return "👍 KHUYẾN KHÍCH!", "Bạn đang có tiến bộ tốt!\nHãy tiếp tục luyện tập để cải thiện hơn nữa!"
        else:
            return "💪 TIẾP TỤC NỖ LỰC!", "Đừng nản lòng! Luyện tập thường xuyên\nsẽ giúp bạn cải thiện tốc độ và độ chính xác!"
            
    def create_control_buttons(self, layout):
        """Tạo các nút điều khiển"""
        buttons_frame = QFrame()
        buttons_frame.setObjectName("popupButtons")
        buttons_layout = QHBoxLayout(buttons_frame)
        buttons_layout.setSpacing(20)
        buttons_layout.setContentsMargins(12, 12, 12, 12)  # Thêm padding cho buttons frame
        
        # Nút bài tiếp (bên trái)
        next_btn = QPushButton("📝 Bài tiếp")
        next_btn.setObjectName("nextButton")
        next_btn.clicked.connect(self.on_new_text)
        buttons_layout.addWidget(next_btn)
        
        # Nút thử lại (bên phải)
        retry_btn = QPushButton("🔄 Thử lại")
        retry_btn.setObjectName("retryButton")
        retry_btn.clicked.connect(self.on_retry)
        buttons_layout.addWidget(retry_btn)
        
        layout.addWidget(buttons_frame)
        
    def on_retry(self):
        """Xử lý khi nhấn nút thử lại"""
        self.retry_requested.emit()
        self.close()
        
    def on_new_text(self):
        """Xử lý khi nhấn nút văn bản mới"""
        self.new_text_requested.emit()
        self.close()
        
    def setup_styles(self):
        """Thiết lập styles cho popup"""
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                           stop:0 #f7fafc, stop:1 #edf2f7);
                border-radius: 15px;
            }
            
            #popupHeader {
                background: rgba(255, 255, 255, 0.9);
                border-radius: 10px;
                border: 1px solid rgba(102, 126, 234, 0.2);
                padding: 5px;  /* Giảm padding từ 10px xuống 5px */
            }
            
            #popupIcon {
                font-size: 40px;  /* Giảm kích thước icon từ 48px xuống 40px */
                margin: 5px 0;   /* Giảm margin từ 10px xuống 5px */
            }
            
            #popupTitle {
                font-size: 20px;  /* Giảm font-size từ 22px xuống 20px */
                font-weight: bold;
                color: #2d3748;
                margin: 3px 0 5px 0;  /* Giảm margin */
            }
            
            #popupStats {
                background: rgba(255, 255, 255, 0.9);
                border-radius: 10px;
                border: 1px solid rgba(102, 126, 234, 0.2);
                /* padding đã được set trong layout, không cần CSS padding */
            }
            
            #statLabel {
                font-size: 12px;
                color: #4a5568;
                font-weight: 500;
            }
            
            #statValue {
                font-size: 16px;
                font-weight: bold;
                color: #667eea;
            }
            
            #popupRating {
                background: rgba(255, 255, 255, 0.9);
                border-radius: 10px;
                border: 1px solid rgba(102, 126, 234, 0.2);
                /* padding đã được set trong layout */
            }
            
            #popupRatingText {
                font-size: 16px;  /* Giảm từ 18px xuống 16px */
                font-weight: bold;
                color: #2d3748;
            }
            
            #popupEncouragement {
                font-size: 13px;  /* Giảm từ 14px xuống 13px */
                color: #4a5568;
                margin-top: 5px;
            }
            
            #popupButtons {
                background: rgba(255, 255, 255, 0.9);
                border-radius: 10px;
                border: 1px solid rgba(102, 126, 234, 0.2);
                /* padding đã được set trong layout */
            }
            
            #retryButton, #nextButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #667eea, stop:1 #764ba2);
                border: none;
                border-radius: 8px;
                padding: 12px 24px;
                font-size: 14px;
                font-weight: 600;
                color: white;
                min-width: 140px;
            }
            
            #retryButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #5a67d8, stop:1 #6b46c1);
            }
            
            #nextButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #48bb78, stop:1 #38a169);
            }
            
            #nextButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #68d391, stop:1 #48bb78);
            }
        """)