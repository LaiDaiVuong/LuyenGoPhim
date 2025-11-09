#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Popup thống kê bài học với nút Bài tiếp và Thử lại
"""

from PyQt5.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QFrame, QGridLayout, QMessageBox)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont, QPixmap


class LessonStatsPopup(QDialog):
    """Popup hiển thị thống kê bài học"""
    
    next_lesson_requested = pyqtSignal()  # Signal yêu cầu bài tiếp theo
    retry_lesson_requested = pyqtSignal()  # Signal yêu cầu thử lại
    
    def __init__(self, lesson_name, accuracy, wpm, time_taken, errors, parent=None):
        super().__init__(parent)
        self.lesson_name = lesson_name
        self.accuracy = accuracy
        self.wpm = wpm
        self.time_taken = time_taken
        self.errors = errors
        
        self.setWindowTitle("🎉 Hoàn thành bài học!")
        self.setFixedSize(500, 400)
        self.setModal(True)
        
        # Thiết lập icon cho popup
        from PyQt5.QtGui import QIcon
        self.setWindowIcon(QIcon("icon.ico"))
        
        self.setup_ui()
        self.setup_styles()
        
    def setup_ui(self):
        """Thiết lập giao diện"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Header
        self.create_header(layout)
        
        # Thống kê chi tiết
        self.create_stats_section(layout)
        
        # Đánh giá kết quả
        self.create_rating_section(layout)
        
        # Nút điều khiển
        self.create_control_buttons(layout)
        
    def create_header(self, parent_layout):
        """Tạo header popup"""
        header_frame = QFrame()
        header_frame.setObjectName("popupHeader")
        
        header_layout = QVBoxLayout(header_frame)
        header_layout.setContentsMargins(15, 15, 15, 15)
        header_layout.setSpacing(10)
        
        # Icon và tiêu đề
        title_layout = QHBoxLayout()
        
        # Icon
        icon_label = QLabel("🎯")
        icon_label.setObjectName("popupIcon")
        title_layout.addWidget(icon_label)
        
        # Tiêu đề
        title_label = QLabel("Chúc mừng! Bạn đã hoàn thành bài học!")
        title_label.setObjectName("popupTitle")
        title_layout.addWidget(title_label)
        
        title_layout.addStretch()
        header_layout.addLayout(title_layout)
        
        # Tên bài học
        lesson_label = QLabel(f"📖 {self.lesson_name}")
        lesson_label.setObjectName("popupLessonName")
        header_layout.addWidget(lesson_label)
        
        parent_layout.addWidget(header_frame)
        
    def create_stats_section(self, parent_layout):
        """Tạo phần thống kê chi tiết"""
        stats_frame = QFrame()
        stats_frame.setObjectName("popupStats")
        
        stats_layout = QGridLayout(stats_frame)
        stats_layout.setContentsMargins(15, 15, 15, 15)
        stats_layout.setSpacing(15)
        
        # Thống kê chính
        self.create_stat_item(stats_layout, 0, 0, "🎯 Độ chính xác", f"{self.accuracy:.1f}%", "accuracy")
        self.create_stat_item(stats_layout, 0, 1, "⚡ Tốc độ gõ", f"{self.wpm} WPM", "wpm")
        self.create_stat_item(stats_layout, 1, 0, "⏱️ Thời gian", f"{self.time_taken}", "time")
        self.create_stat_item(stats_layout, 1, 1, "❌ Số lỗi", f"{self.errors}", "errors")
        
        parent_layout.addWidget(stats_frame)
        
    def create_stat_item(self, layout, row, col, label_text, value_text, object_name):
        """Tạo một item thống kê"""
        frame = QFrame()
        frame.setObjectName("statItem")
        
        frame_layout = QVBoxLayout(frame)
        frame_layout.setContentsMargins(10, 10, 10, 10)
        frame_layout.setSpacing(5)
        
        # Label
        label = QLabel(label_text)
        label.setObjectName("statLabel")
        frame_layout.addWidget(label)
        
        # Value
        value = QLabel(value_text)
        value.setObjectName("statValue")
        value.setObjectName(object_name)
        frame_layout.addWidget(value)
        
        layout.addWidget(frame, row, col)
        
    def create_rating_section(self, parent_layout):
        """Tạo phần đánh giá kết quả"""
        rating_frame = QFrame()
        rating_frame.setObjectName("popupRating")
        
        rating_layout = QVBoxLayout(rating_frame)
        rating_layout.setContentsMargins(15, 15, 15, 15)
        rating_layout.setSpacing(10)
        
        # Đánh giá
        rating_text = self.get_rating_text()
        rating_label = QLabel(rating_text)
        rating_label.setObjectName("popupRatingText")
        rating_label.setAlignment(Qt.AlignCenter)
        rating_layout.addWidget(rating_label)
        
        # Khuyến khích
        encouragement = self.get_encouragement_text()
        encouragement_label = QLabel(encouragement)
        encouragement_label.setObjectName("popupEncouragement")
        encouragement_label.setAlignment(Qt.AlignCenter)
        encouragement_label.setWordWrap(True)
        rating_layout.addWidget(encouragement_label)
        
        parent_layout.addWidget(rating_frame)
        
    def create_control_buttons(self, parent_layout):
        """Tạo nút điều khiển"""
        button_frame = QFrame()
        button_frame.setObjectName("popupButtons")
        
        button_layout = QHBoxLayout(button_frame)
        button_layout.setContentsMargins(15, 15, 15, 15)
        button_layout.setSpacing(15)
        
        # Nút bài tiếp theo (bên trái)
        next_btn = QPushButton("➡️ Bài tiếp")
        next_btn.setObjectName("nextButton")
        next_btn.clicked.connect(self.next_lesson_clicked)
        button_layout.addWidget(next_btn)
        
        button_layout.addStretch()
        
        # Nút thử lại (bên phải)
        retry_btn = QPushButton("🔄 Thử lại")
        retry_btn.setObjectName("retryButton")
        retry_btn.clicked.connect(self.retry_lesson)
        button_layout.addWidget(retry_btn)
        
        parent_layout.addWidget(button_frame)
        
    def get_rating_text(self):
        """Lấy text đánh giá dựa trên kết quả"""
        if self.accuracy >= 95 and self.wpm >= 40:
            return "🌟 XUẤT SẮC! Bạn đã làm rất tốt!"
        elif self.accuracy >= 90 and self.wpm >= 30:
            return "👍 TỐT! Kết quả khá ấn tượng!"
        elif self.accuracy >= 80 and self.wpm >= 20:
            return "👌 KHÁ! Tiếp tục luyện tập nhé!"
        else:
            return "💪 CỐ GẮNG! Hãy luyện tập thêm!"
            
    def get_encouragement_text(self):
        """Lấy text khuyến khích"""
        if self.accuracy >= 95:
            return "Bạn đã thành thạo bài học này! Hãy thử bài khó hơn!"
        elif self.accuracy >= 90:
            return "Kết quả rất tốt! Chỉ cần luyện thêm một chút nữa!"
        elif self.accuracy >= 80:
            return "Bạn đang tiến bộ! Hãy cố gắng giảm lỗi gõ!"
        else:
            return "Đừng nản lòng! Luyện tập thường xuyên sẽ giúp bạn cải thiện!"
            
    def retry_lesson(self):
        """Thử lại bài học"""
        self.retry_lesson_requested.emit()
        self.accept()
        
    def next_lesson_clicked(self):
        """Chuyển sang bài tiếp theo"""
        self.next_lesson_requested.emit()
        self.accept()
        
    def setup_styles(self):
        """Thiết lập CSS cho popup"""
        self.setStyleSheet("""
            QDialog {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                           stop:0 #667eea, stop:1 #764ba2);
                border-radius: 15px;
            }
            
            #popupHeader {
                background: rgba(255, 255, 255, 0.95);
                border-radius: 10px;
                border: 2px solid rgba(102, 126, 234, 0.3);
            }
            
            #popupIcon {
                font-size: 24px;
            }
            
            #popupTitle {
                font-size: 18px;
                font-weight: bold;
                color: #2d3748;
            }
            
            #popupLessonName {
                font-size: 14px;
                color: #4a5568;
                font-weight: 500;
            }
            
            #popupStats {
                background: rgba(255, 255, 255, 0.9);
                border-radius: 10px;
                border: 1px solid rgba(102, 126, 234, 0.2);
            }
            
            #statItem {
                background: rgba(255, 255, 255, 0.7);
                border-radius: 8px;
                border: 1px solid rgba(102, 126, 234, 0.1);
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
            }
            
            #popupRatingText {
                font-size: 16px;
                font-weight: bold;
                color: #2d3748;
            }
            
            #popupEncouragement {
                font-size: 14px;
                color: #4a5568;
            }
            
            #popupButtons {
                background: rgba(255, 255, 255, 0.9);
                border-radius: 10px;
                border: 1px solid rgba(102, 126, 234, 0.2);
            }
            
            #retryButton, #nextButton, #closeButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #667eea, stop:1 #764ba2);
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 14px;
                font-weight: 600;
                color: white;
                min-width: 120px;
            }
            
            #retryButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #5a67d8, stop:1 #6b46c1);
            }
            
            #nextButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #48bb78, stop:1 #38a169);
            }
            
            #closeButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                           stop:0 #f56565, stop:1 #e53e3e);
            }
        """)





