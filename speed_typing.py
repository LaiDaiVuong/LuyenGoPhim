#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module luyện gõ nhanh với văn bản tiếng Việt
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
                          QLabel, QTextEdit, QLineEdit, QFrame, QGridLayout,
                          QProgressBar, QComboBox, QSpinBox)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QFont, QTextCharFormat, QColor, QTextCursor

from data.lessons import SPEED_TEXTS, get_random_speed_text
from speed_typing_stats_popup import SpeedTypingStatsPopup


class SpeedTyping(QWidget):
    """Widget luyện gõ nhanh"""
    
    def __init__(self):
        super().__init__()
        self.current_text = ""
        self.user_input = ""
        self.current_position = 0
        self.start_time = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)
        self.elapsed_time = 0
        self.countdown_time = 10 * 60  # 10 phút tính bằng giây
        self.is_typing = False
        self.best_wpm = 0
        self.best_accuracy = 0
        
        self.setup_ui()
        self.connect_signals()
        self.load_new_text()
        
    def setup_ui(self):
        """Thiết lập giao diện"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        
        # Tiêu đề
        title = QLabel("⚡ Luyện gõ nhanh")
        title.setObjectName("pageTitle")
        layout.addWidget(title)
        
        # Header với điều khiển
        self.create_header(layout)
        
        # Khu vực hiển thị văn bản
        self.create_text_display(layout)
        
        # Khu vực nhập liệu
        self.create_input_area(layout)
        
        # Thống kê và điều khiển
        self.create_stats_and_controls(layout)
        
    def create_header(self, parent_layout):
        """Tạo header với điều khiển"""
        header_frame = QFrame()
        header_frame.setObjectName("statsDisplay")
        
        header_layout = QHBoxLayout(header_frame)
        header_layout.setSpacing(20)
        
        # Điều khiển
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(10)
        
        # Nút tải văn bản mới
        self.new_text_btn = QPushButton("📄 Văn bản mới")
        self.new_text_btn.setObjectName("practiceButton")
        controls_layout.addWidget(self.new_text_btn)
        
        # Nút bắt đầu lại
        self.restart_btn = QPushButton("🔄 Bắt đầu lại")
        self.restart_btn.setObjectName("practiceButton")
        self.restart_btn.setEnabled(False)
        controls_layout.addWidget(self.restart_btn)
        
        header_layout.addLayout(controls_layout)
        header_layout.addStretch()
        
        # Thống kê tốt nhất
        best_stats_layout = QHBoxLayout()
        best_stats_layout.setSpacing(15)
        
        self.best_wpm_label = QLabel("🏆 Tốt nhất: 0 WPM")
        self.best_wpm_label.setObjectName("statLabel")
        best_stats_layout.addWidget(self.best_wpm_label)
        
        self.best_accuracy_label = QLabel("🎯 Chính xác: 0%")
        self.best_accuracy_label.setObjectName("statLabel")
        best_stats_layout.addWidget(self.best_accuracy_label)
        
        header_layout.addLayout(best_stats_layout)
        
        parent_layout.addWidget(header_frame)
        
    def create_text_display(self, parent_layout):
        """Tạo khu vực hiển thị văn bản"""
        # Frame chứa text display
        text_frame = QFrame()
        text_frame.setObjectName("textDisplay")
        text_frame.setMinimumHeight(250)
        
        text_layout = QVBoxLayout(text_frame)
        text_layout.setContentsMargins(20, 20, 20, 20)
        text_layout.setSpacing(10)
        
        # Label hướng dẫn
        instruction = QLabel("Gõ nhanh và chính xác văn bản bên dưới:")
        instruction.setObjectName("statLabel")
        text_layout.addWidget(instruction)
        
        # Text display
        self.text_display = QTextEdit()
        self.text_display.setObjectName("textDisplay")
        self.text_display.setReadOnly(True)
        font = QFont("Consolas")
        font.setPointSize(28)  # Giảm kích thước font
        font.setStyleStrategy(QFont.PreferAntialias)
        self.text_display.setFont(font)
        self.text_display.setFixedHeight(180)
        text_layout.addWidget(self.text_display)
        
        parent_layout.addWidget(text_frame)
        
    def create_input_area(self, parent_layout):
        """Tạo khu vực nhập liệu"""
        input_frame = QFrame()
        input_frame.setObjectName("statsDisplay")
        
        input_layout = QVBoxLayout(input_frame)
        input_layout.setContentsMargins(15, 15, 15, 15)
        input_layout.setSpacing(10)
        
        # Label hướng dẫn
        input_label = QLabel("Nhập văn bản (Enter để kết thúc):")
        input_label.setObjectName("statLabel")
        input_layout.addWidget(input_label)
        
        # Input field
        self.input_field = QTextEdit()  # Chuyển sang QTextEdit
        self.input_field.setObjectName("inputField")
        font = QFont("Consolas")
        font.setPointSize(28)  # Giảm kích thước font
        font.setStyleStrategy(QFont.PreferAntialias)
        self.input_field.setFont(font)
        self.input_field.setFixedHeight(400)
        self.input_field.setPlaceholderText("Bắt đầu gõ...")
        self.input_field.setAcceptRichText(False)  # Chỉ chấp nhận plain text
        self.input_field.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)  # Ẩn thanh cuộn dọc
        input_layout.addWidget(self.input_field)
        
        parent_layout.addWidget(input_frame)
        
    def create_stats_and_controls(self, parent_layout):
        """Tạo thống kê và điều khiển"""
        stats_frame = QFrame()
        stats_frame.setObjectName("statsDisplay")
        
        stats_layout = QGridLayout(stats_frame)
        stats_layout.setSpacing(15)
        
        # Đồng hồ ở đầu
        self.time_label = self.create_stat_item(stats_layout, 0, 0, "⏱️ Đã gõ", "0:00", "time_label")
        self.countdown_label = self.create_stat_item(stats_layout, 0, 1, "⏰ Còn lại", "10:00", "countdown_label")
        
        # Các thống kê khác
        self.wpm_label = self.create_stat_item(stats_layout, 0, 2, "📊 WPM", "0", "wpm_label")
        self.accuracy_label = self.create_stat_item(stats_layout, 0, 3, "✅ Chính xác", "0%", "accuracy_label")
        self.chars_label = self.create_stat_item(stats_layout, 0, 4, "🔤 Ký tự", "0", "chars_typed_label")
        self.errors_label = self.create_stat_item(stats_layout, 0, 5, "❌ Lỗi", "0", "errors_label")
        self.avg_wpm_label = self.create_stat_item(stats_layout, 0, 6, "📈 TB", "0", "avg_wpm_label")
        self.progress_label = self.create_stat_item(stats_layout, 0, 7, "📝 Tiến độ", "0/0", "progress_label")
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("progressBar")
        stats_layout.addWidget(self.progress_bar, 1, 0, 1, 8)  # Span across all 8 columns
        
        parent_layout.addWidget(stats_frame)
        
    def create_stat_item(self, layout, row, col, label_text, value_text, object_name):
        """Tạo một item thống kê"""
        frame = QFrame()
        frame.setObjectName("statsDisplay")
        frame.setFixedWidth(130)  # Đặt chiều rộng cố định cho mỗi ô thống kê
        
        frame_layout = QVBoxLayout(frame)
        frame_layout.setContentsMargins(5, 5, 5, 5)  # Giảm padding
        frame_layout.setSpacing(2)  # Giảm khoảng cách giữa label và value
        
        label = QLabel(label_text)
        label.setObjectName("statLabel")
        label.setFont(QFont("Segoe UI", 9))  # Giảm font size của label
        frame_layout.addWidget(label)
        
        value = QLabel(value_text)
        value.setObjectName("statValue")
        value.setObjectName(object_name)
        value.setFont(QFont("Segoe UI", 10, QFont.Bold))  # Font to hơn cho giá trị
        frame_layout.addWidget(value)
        
        layout.addWidget(frame, row, col)
        return value
        
    def connect_signals(self):
        """Kết nối các signal"""
        # Kết nối input field - textChanged cho QTextEdit
        self.input_field.textChanged.connect(self.on_text_changed)
        
        # Kết nối các nút
        self.new_text_btn.clicked.connect(self.load_new_text)
        self.restart_btn.clicked.connect(self.reset_typing_state)  # Sửa tên phương thức
        
    def load_new_text(self):
        """Tải văn bản mới"""
        self.current_text = get_random_speed_text()
        self.display_text()
        self.reset_typing_state()
        
    def display_text(self):
        """Hiển thị văn bản"""
        self.text_display.clear()
        
        # Tạo format cho văn bản
        cursor = self.text_display.textCursor()
        cursor.insertText(self.current_text)
        
        # Đặt cursor về đầu
        cursor.setPosition(0)
        self.text_display.setTextCursor(cursor)
        
    def reset_typing_state(self):
        """Reset trạng thái gõ"""
        self.user_input = ""
        self.current_position = 0
        self.elapsed_time = 0
        self.start_time = None
        self.is_typing = False
        
        # Reset input field
        self.input_field.clear()
        self.input_field.setEnabled(True)
        self.input_field.setFocus()
        
        # Reset thống kê
        self.update_stats()
        
        # Reset progress
        self.progress_bar.setValue(0)
        
        # Stop timer
        self.timer.stop()
        
        # Enable restart button
        self.restart_btn.setEnabled(True)
        
    def on_text_changed(self):
        """Xử lý khi văn bản thay đổi"""
        if not self.current_text:
            return
            
        text = self.input_field.toPlainText()
            
        # Bắt đầu timer nếu chưa bắt đầu
        if not self.is_typing and text:
            self.is_typing = True
            self.start_time = QTimer()
            self.timer.start(100)  # Update mỗi 100ms
            
        self.user_input = text
        self.current_position = len(text)
        
        # Cập nhật hiển thị
        self.highlight_text()
        self.update_stats()
        
        # Kiểm tra hoàn thành
        if len(text) >= len(self.current_text):
            self.finish_typing()
            
    def highlight_text(self):
        """Đánh dấu văn bản đã gõ"""
        if not self.current_text:
            return
            
        text = self.current_text
        user_text = self.user_input
        
        # Clear formatting
        cursor = self.text_display.textCursor()
        cursor.select(QTextCursor.Document)
        cursor.setCharFormat(QTextCharFormat())
        
        # Highlight correct characters
        correct_format = QTextCharFormat()
        correct_format.setBackground(QColor("#c6f6d5"))
        correct_format.setForeground(QColor("#22543d"))
        
        # Highlight incorrect characters
        incorrect_format = QTextCharFormat()
        incorrect_format.setBackground(QColor("#fed7d7"))
        incorrect_format.setForeground(QColor("#742a2a"))
        
        # Highlight current character
        current_format = QTextCharFormat()
        current_format.setBackground(QColor("#bee3f8"))
        current_format.setForeground(QColor("#2a4365"))
        current_format.setFontWeight(QFont.Weight.Bold)
        
        # Apply formatting
        for i in range(len(user_text)):
            if i < len(text):
                cursor.setPosition(i)
                cursor.movePosition(QTextCursor.Right, QTextCursor.KeepAnchor)
                
                if user_text[i] == text[i]:
                    cursor.setCharFormat(correct_format)
                else:
                    cursor.setCharFormat(incorrect_format)
                    
        # Highlight current character
        if self.current_position < len(text):
            cursor.setPosition(self.current_position)
            cursor.movePosition(QTextCursor.Right, QTextCursor.KeepAnchor)
            cursor.setCharFormat(current_format)
            
        # Đặt cursor về vị trí hiện tại
        cursor.setPosition(self.current_position)
        self.text_display.setTextCursor(cursor)
        
    def update_stats(self):
        """Cập nhật thống kê"""
        if not self.current_text:
            return
            
        # Thời gian đã gõ (Phút:Giây)
        elapsed_minutes = int(self.elapsed_time // 60)
        elapsed_seconds = int(self.elapsed_time % 60)
        time_text = f"{elapsed_minutes}:{elapsed_seconds:02d}"
        self.time_label.setText(time_text)
        
        # Thời gian còn lại (Phút:Giây)
        remaining = max(0, self.countdown_time - self.elapsed_time)
        remaining_minutes = int(remaining // 60)
        remaining_seconds = int(remaining % 60)
        countdown_text = f"{remaining_minutes}:{remaining_seconds:02d}"
        self.countdown_label.setText(countdown_text)
        
        # Tốc độ (WPM)
        if self.elapsed_time > 0 and self.current_position > 0:
            wpm = int((self.current_position / 5) * (60 / self.elapsed_time))
            self.wpm_label.setText(str(wpm))
            self.avg_wpm_label.setText(f"{wpm} WPM")
        else:
            self.wpm_label.setText("0")
            self.avg_wpm_label.setText("0 WPM")
            
        # Độ chính xác
        if self.current_position > 0:
            correct_chars = 0
            errors = 0
            for i in range(min(self.current_position, len(self.current_text))):
                if i < len(self.user_input):
                    if self.user_input[i] == self.current_text[i]:
                        correct_chars += 1
                    else:
                        errors += 1
                        
            accuracy = int((correct_chars / self.current_position) * 100)
            self.accuracy_label.setText(f"{accuracy}%")
            self.errors_label.setText(str(errors))
        else:
            self.accuracy_label.setText("0%")
            self.errors_label.setText("0")
            
        # Tiến độ
        total_chars = len(self.current_text)
        progress_text = f"{self.current_position}/{total_chars}"
        self.progress_label.setText(progress_text)
        
        # Ký tự đã gõ
        self.chars_label.setText(str(self.current_position))
            
        # Progress bar
        progress_percent = int((self.current_position / total_chars) * 100)
        self.progress_bar.setValue(progress_percent)
        
        # Kiểm tra hết thời gian
        if remaining == 0:
            self.finish_typing()
        
    def update_timer(self):
        """Cập nhật timer"""
        self.elapsed_time += 0.1  # Tăng 0.1 giây vì timer interval là 100ms
        self.update_stats()
        
    def finish_typing(self):
        """Kết thúc gõ"""
        if not self.current_text:
            return
            
        # Dừng timer
        self.timer.stop()
        self.is_typing = False
        
        # Disable input
        self.input_field.setEnabled(False)
        
        # Tính toán kết quả cuối cùng
        correct_chars = 0
        errors = 0
        for i in range(len(self.current_text)):
            if i < len(self.user_input):
                if self.user_input[i] == self.current_text[i]:
                    correct_chars += 1
                else:
                    errors += 1
            else:
                errors += 1
                
        accuracy = (correct_chars / len(self.current_text)) * 100
        wpm = int((len(self.current_text) / 5) * (60 / max(self.elapsed_time, 1)))
        
        # Cập nhật kỷ lục
        if wpm > self.best_wpm:
            self.best_wpm = wpm
            self.best_wpm_label.setText(f"🏆 Tốt nhất: {wpm} WPM")
            
        if accuracy > self.best_accuracy:
            self.best_accuracy = accuracy
            self.best_accuracy_label.setText(f"🎯 Chính xác: {accuracy:.1f}%")
            
        # Hiển thị kết quả
        self.show_completion_result(accuracy, wpm, errors)
        
    def show_completion_result(self, accuracy, wpm, errors):
        """Hiển thị kết quả hoàn thành với popup đẹp"""
        # Tính thời gian hoàn thành
        time_taken = self.elapsed_time
        
        # Tạo popup thống kê
        popup = SpeedTypingStatsPopup(accuracy, wpm, time_taken, errors, self)
        
        # Kết nối signals
        popup.new_text_requested.connect(self.load_new_text)
        popup.retry_requested.connect(self.retry_current_text)
        
        # Hiển thị popup
        popup.exec_()
        
    def retry_current_text(self):
        """Thử lại văn bản hiện tại"""
        # Reset trạng thái
        self.user_input = ""
        self.current_position = 0
        self.start_time = None
        self.elapsed_time = 0
        self.is_typing = False
        
        # Reset giao diện
        self.input_field.clear()
        self.input_field.setEnabled(True)
        self.input_field.setFocus()
        
        # Reset progress bar
        self.progress_bar.setValue(0)
        
        # Reset timer
        self.timer.stop()
        self.countdown_time = 10 * 60  # 10 phút mặc định
        self.update_stats()  # Cập nhật hiển thị
        
        # Hiển thị lại văn bản với highlighting reset
        self.highlight_text()