#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module trò chơi luyện gõ phím
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QTextEdit, QLineEdit, QFrame, QGridLayout,
                             QProgressBar, QMessageBox, QComboBox, QSpinBox)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QFont, QTextCharFormat, QColor, QTextCursor, QIcon
from text_effects import FireEffect, LightningEffect

from data.lessons import GAME_TEXTS, get_random_game_text


class TypingGame(QWidget):
    """Widget trò chơi luyện gõ phím"""
    
    def __init__(self):
        super().__init__()
        self.current_text = ""
        self.user_input = ""
        self.current_position = 0
        self.start_time = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)
        self.elapsed_time = 0
        self.is_playing = False
        self.score = 0
        self.level = 1
        self.lives = 3
        self.combo = 0
        self.max_combo = 0
        
        # Các biến cho chế độ chơi
        self.current_mode = "Luyện gõ cơ bản"
        self.time_limit = 0  # Giới hạn thời gian cho chế độ đua
        self.target_wpm = 0  # Tốc độ mục tiêu cho chế độ thử thách
        self.mistakes_allowed = 3  # Số lỗi cho phép trong chế độ sinh tồn
        
        # Biến theo dõi từ hiện tại
        self.current_word = ""  # Từ đang gõ
        self.word_start_pos = 0  # Vị trí bắt đầu của từ hiện tại
        self.total_errors = 0  # Số lượng từ gõ sai
        self.word_accuracy = 1.0  # Độ chính xác của từ hiện tại
        
        # Hiệu ứng
        self._fire_effect = None  # Khởi tạo lazy
        self._lightning_effect = None  # Khởi tạo lazy
        self.current_effect = None
        self.effect_intensity = 0.0
        
        self.__post_init__()
        
    @property
    def fire_effect(self):
        if self._fire_effect is None:
            self._fire_effect = FireEffect()
        return self._fire_effect
        
    @property
    def lightning_effect(self):
        if self._lightning_effect is None:
            self._lightning_effect = LightningEffect()
        return self._lightning_effect
    
    def __post_init__(self):
        """Khởi tạo giao diện sau khi các thuộc tính đã được thiết lập"""
        self.setup_ui()
        self.connect_signals()
        self.start_new_game()
        
    def setup_ui(self):
        """Thiết lập giao diện"""
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(10)
        self.setLayout(layout)
        
        # Tiêu đề
        title = QLabel("🎮 Trò chơi gõ phím")
        title.setObjectName("pageTitle")
        layout.addWidget(title)
        
        # Header với thông tin game
        self.create_game_header(layout)
        
        # Khu vực hiển thị văn bản
        self.create_text_display(layout)
        
        # Khu vực nhập liệu
        self.create_input_area(layout)
        
        # Thống kê và điều khiển
        self.create_stats_and_controls(layout)
        
    def create_game_header(self, parent_layout):
        """Tạo header với thông tin game"""
        header_frame = QFrame()
        header_frame.setObjectName("statsDisplay")
        
        header_layout = QHBoxLayout(header_frame)
        header_layout.setSpacing(20)
        
        # Menu chọn chế độ chơi
        mode_layout = QHBoxLayout()
        mode_label = QLabel("Chế độ:")
        self.mode_combo = QComboBox()
        self.mode_combo.addItems([
            "Luyện gõ cơ bản",
            "Thử thách tốc độ", 
            "Đua thời gian",
            "Sinh tồn"
        ])
        self.mode_combo.currentIndexChanged.connect(self.on_game_mode_changed)
        mode_layout.addWidget(mode_label)
        mode_layout.addWidget(self.mode_combo)
        header_layout.addLayout(mode_layout)
        
        # Thông tin game
        game_info_layout = QVBoxLayout()
        game_info_layout.setSpacing(5)
        
        self.level_label = QLabel("🎯 Cấp độ: 1")
        self.level_label.setObjectName("title-medium")
        game_info_layout.addWidget(self.level_label)
        
        self.lives_label = QLabel("❤️ Mạng: 3")
        self.lives_label.setObjectName("statLabel")
        game_info_layout.addWidget(self.lives_label)
        
        header_layout.addLayout(game_info_layout)
        header_layout.addStretch()
        
        # Điều khiển
        controls_layout = QHBoxLayout()
        controls_layout.setSpacing(10)
        
        # Nút bắt đầu game mới
        self.new_game_btn = QPushButton("🎮 Game mới")
        self.new_game_btn.setObjectName("practiceButton")
        controls_layout.addWidget(self.new_game_btn)
        
        header_layout.addLayout(controls_layout)
        
        parent_layout.addWidget(header_frame)
        
    def create_text_display(self, parent_layout):
        """Tạo khu vực hiển thị văn bản"""
        # Frame chứa text display
        text_frame = QFrame()
        text_frame.setObjectName("gameArea")
        text_frame.setMinimumHeight(200)
        
        text_layout = QVBoxLayout(text_frame)
        text_layout.setContentsMargins(20, 20, 20, 20)
        text_layout.setSpacing(10)
        
        # Label hướng dẫn
        instruction = QLabel("Gõ nhanh để ghi điểm! Mỗi lỗi sẽ mất 1 mạng.")
        instruction.setObjectName("statLabel")
        text_layout.addWidget(instruction)
        
        # Text display
        self.text_display = QTextEdit()
        self.text_display.setObjectName("textDisplay")
        self.text_display.setReadOnly(True)
        self.text_display.setFont(QFont("Consolas", 16))
        self.text_display.setMinimumHeight(150)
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
        input_label = QLabel("Nhập văn bản:")
        input_label.setObjectName("statLabel")
        input_layout.addWidget(input_label)
        
        # Input field
        self.input_field = QLineEdit()
        self.input_field.setObjectName("inputField")
        self.input_field.setFont(QFont("Consolas", 16))
        self.input_field.setPlaceholderText("Bắt đầu gõ...")
        input_layout.addWidget(self.input_field)
        
        parent_layout.addWidget(input_frame)
        
    def create_stats_and_controls(self, parent_layout):
        """Tạo thống kê và điều khiển"""
        stats_frame = QFrame()
        stats_frame.setObjectName("statsDisplay")
        
        stats_layout = QGridLayout(stats_frame)
        stats_layout.setSpacing(15)
        
        # Thống kê game
        self.create_stat_item(stats_layout, 0, 0, "🏆 Điểm số", "0", "score_label")
        self.create_stat_item(stats_layout, 0, 1, "🔥 Combo", "0", "combo_label")
        self.create_stat_item(stats_layout, 0, 2, "📊 Tốc độ (WPM)", "0", "wpm_label")
        self.create_stat_item(stats_layout, 0, 3, "✅ Độ chính xác", "0%", "accuracy_label")
        
        # Thống kê chi tiết
        self.create_stat_item(stats_layout, 1, 0, "⏱️ Thời gian", "00:00", "time_label")
        self.create_stat_item(stats_layout, 1, 1, "📝 Tiến độ", "0/0", "progress_label")
        self.create_stat_item(stats_layout, 1, 2, "❌ Lỗi", "0", "errors_label")
        self.create_stat_item(stats_layout, 1, 3, "🎯 Combo tối đa", "0", "max_combo_label")
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("progressBar")
        stats_layout.addWidget(self.progress_bar, 2, 0, 1, 4)
        
        parent_layout.addWidget(stats_frame)
        
    def create_stat_item(self, layout, row, col, label_text, value_text, object_name):
        """Tạo một item thống kê"""
        frame = QFrame()
        frame.setObjectName("statsDisplay")
        
        frame_layout = QVBoxLayout(frame)
        frame_layout.setContentsMargins(10, 10, 10, 10)
        frame_layout.setSpacing(5)
        
        label = QLabel(label_text)
        label.setObjectName("statLabel")
        frame_layout.addWidget(label)
        
        value = QLabel(value_text)
        value.setObjectName("statValue")
        value.setObjectName(object_name)
        frame_layout.addWidget(value)
        
        layout.addWidget(frame, row, col)
        
    def connect_signals(self):
        """Kết nối các signal"""
        # Kết nối input field
        self.input_field.textChanged.connect(self.on_text_changed)
        self.input_field.returnPressed.connect(self.complete_text)
        
        # Kết nối buttons
        self.new_game_btn.clicked.connect(self.start_new_game)
        
    def on_game_mode_changed(self, index):
        """Xử lý khi người chơi chọn chế độ chơi khác"""
        self.current_mode = self.mode_combo.currentText()
        if self.is_playing:
            reply = QMessageBox.question(
                self, 
                "Đổi chế độ chơi", 
                "Bạn có muốn bắt đầu game mới với chế độ này không?",
                QMessageBox.Yes | QMessageBox.No
            )
            if reply == QMessageBox.Yes:
                self.start_new_game()
    
    def start_new_game(self):
        """Bắt đầu một game mới"""
        self.current_text = get_random_game_text()
        self.text_display.setPlainText(self.current_text)
        self.current_position = 0
        self.elapsed_time = 0
        self.is_playing = True
        self.input_field.clear()
        self.input_field.setFocus()
        self.score = 0
        self.combo = 0
        self.total_errors = 0
        self.word_accuracy = 1.0
        self.lives = 3  # Reset mạng cho tất cả các chế độ
        
        # Thiết lập thông số cho từng chế độ chơi
        if self.current_mode == "Đua thời gian":
            self.time_limit = 60  # 60 giây
            self.timer.start(1000)
        elif self.current_mode == "Thử thách tốc độ":
            self.target_wpm = 40  # Mục tiêu 40 từ/phút
            self.timer.start(1000)
        elif self.current_mode == "Sinh tồn":
            self.mistakes_allowed = 3
            self.timer.start(1000)
        else:  # Chế độ luyện gõ cơ bản
            self.timer.start(1000)
            
        self.update_stats()
        
    def load_new_text(self):
        """Tải văn bản mới"""
        self.current_text = get_random_game_text()
        self.display_text()
        
    def display_text(self):
        """Hiển thị văn bản"""
        self.text_display.clear()
        
        # Tạo format cho văn bản
        cursor = self.text_display.textCursor()
        cursor.insertText(self.current_text)
        
        # Đặt cursor về đầu
        cursor.setPosition(0)
        self.text_display.setTextCursor(cursor)
        
    def reset_game_state(self):
        """Reset trạng thái game"""
        self.user_input = ""
        self.current_position = 0
        self.elapsed_time = 0
        self.start_time = None
        self.is_playing = False
        self.lives = 3  # Reset mạng
        
        # Reset từ hiện tại
        self.current_word = ""
        self.word_start_pos = 0
        self.total_errors = 0
        
        # Reset input field
        self.input_field.clear()
        
        # Reset thống kê
        self.update_stats()
        
        # Reset progress
        self.progress_bar.setValue(0)
        
        # Stop timer
        self.timer.stop()
        
        # Reset hiệu ứng
        self.text_display.setGraphicsEffect(None)
        self.current_effect = None
        self.effect_intensity = 0.0
        
    def on_text_changed(self, text):
        """Xử lý khi văn bản thay đổi"""
        if not self.current_text or self.lives <= 0:
            return
            
        # Bắt đầu timer nếu chưa bắt đầu
        if not self.is_playing and text:
            self.is_playing = True
            self.start_time = QTimer()
            self.timer.start(100)  # Update mỗi 100ms
        
        # Xử lý khi nhấn space hoặc enter
        if text and (text[-1] == ' ' or text[-1] == '\n'):
            # Lấy từ vừa gõ xong (bỏ ký tự space/enter cuối)
            self.current_word = text[self.word_start_pos:-1]
            # Kiểm tra từ
            self.check_word()
            # Cập nhật vị trí bắt đầu từ mới
            self.word_start_pos = len(text)
            self.current_word = ""
        else:
            # Thêm ký tự vào từ hiện tại
            if len(text) > self.word_start_pos:
                self.current_word = text[self.word_start_pos:]
        
        self.user_input = text
        self.current_position = len(text)
        
        # Cập nhật hiển thị
        self.highlight_text()
        self.update_stats()
        
        # Kiểm tra hoàn thành
        if len(text) >= len(self.current_text):
            self.complete_text()
            
    def check_word(self):
        """Kiểm tra từ vừa gõ xong"""
        # Lấy từ đúng từ văn bản gốc
        target_start = self.word_start_pos
        target_end = min(len(self.current_text), self.current_position)
        target_word = self.current_text[target_start:target_end].strip()
        
        # So sánh với từ vừa gõ
        if not target_word or not self.current_word:
            return
            
        # Tính độ chính xác của từ
        matched_chars = sum(1 for a, b in zip(self.current_word, target_word) if a == b)
        word_length = max(len(self.current_word), len(target_word))
        self.word_accuracy = matched_chars / word_length if word_length > 0 else 1.0
        
        if self.word_accuracy < 0.8:  # Nếu gõ sai quá 20% từ
            self.lives -= 1
            self.combo = 0
            self.total_errors += 1
            self.lives_label.setText(f"❤️ Mạng: {self.lives}")
            
            if self.lives <= 0:
                self.game_over("Hết mạng! Game kết thúc.")
                return
        else:
            # Gõ đúng hoặc gần đúng
            self.combo += 1
            if self.combo > self.max_combo:
                self.max_combo = self.combo
                
            # Tính điểm dựa trên độ chính xác
            self.score += int(10 * self.combo * self.word_accuracy)
                    
    def update_effects(self):
        """Cập nhật hiệu ứng dựa trên độ chính xác của từ và combo"""
        # Đã vô hiệu hóa hiệu ứng để tránh lỗi crash
        if self.current_effect:
            self.text_display.setGraphicsEffect(None)
            self.current_effect = None
        return

    def highlight_text(self):
        """Đánh dấu văn bản đã gõ với hiệu ứng từng từ"""
        if not self.current_text:
            return
            
        text = self.current_text
        user_text = self.user_input
        
        # Clear formatting
        cursor = self.text_display.textCursor()
        cursor.select(QTextCursor.Document)
        cursor.setCharFormat(QTextCharFormat())
        
        # Văn bản đã gõ hoàn thành (trước từ hiện tại)
        completed_format = QTextCharFormat()
        completed_format.setBackground(QColor("#e6ffe6"))  # Xanh nhạt
        completed_format.setForeground(QColor("#22543d"))
        
        # Từ đang gõ
        current_word_format = QTextCharFormat()
        current_word_format.setBackground(QColor("#fff7e6"))  # Vàng nhạt
        current_word_format.setForeground(QColor("#2a4365"))
        
        # Văn bản chưa gõ
        remaining_format = QTextCharFormat()
        remaining_format.setForeground(QColor("#666666"))  # Xám
        
        # Highlight từ hiện tại
        cursor.setPosition(self.word_start_pos)
        cursor.setPosition(self.current_position, QTextCursor.KeepAnchor)
        cursor.setCharFormat(current_word_format)
        
        # Highlight phần đã hoàn thành
        if self.word_start_pos > 0:
            cursor.setPosition(0)
            cursor.setPosition(self.word_start_pos, QTextCursor.KeepAnchor)
            cursor.setCharFormat(completed_format)
            
        # Highlight phần còn lại
        if self.current_position < len(text):
            cursor.setPosition(self.current_position)
            cursor.setPosition(len(text), QTextCursor.KeepAnchor)
            cursor.setCharFormat(remaining_format)
            
        # Đặt cursor về vị trí hiện tại
        cursor.setPosition(self.current_position)
        self.text_display.setTextCursor(cursor)
        
        # Cập nhật hiệu ứng
        self.update_effects()
        
        # Cập nhật hiệu ứng
        self.update_effects()
        
    def update_stats(self):
        """Cập nhật thống kê"""
        if not self.current_text:
            return
            
        # Điểm số
        self.findChild(QLabel, "score_label").setText(str(self.score))
        
        # Combo
        self.findChild(QLabel, "combo_label").setText(str(self.combo))
        self.findChild(QLabel, "max_combo_label").setText(str(self.max_combo))
        
        # Mạng
        self.lives_label.setText(f"❤️ Mạng: {self.lives}")
        
        # Thời gian
        time_text = f"{self.elapsed_time // 60:02d}:{self.elapsed_time % 60:02d}"
        self.findChild(QLabel, "time_label").setText(time_text)
        
        # Tốc độ (WPM)
        if self.elapsed_time > 0 and self.current_position > 0:
            wpm = int((self.current_position / 5) * (60 / self.elapsed_time))
            self.findChild(QLabel, "wpm_label").setText(str(wpm))
        else:
            self.findChild(QLabel, "wpm_label").setText("0")
            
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
            self.findChild(QLabel, "accuracy_label").setText(f"{accuracy}%")
            self.findChild(QLabel, "errors_label").setText(str(errors))
        else:
            self.findChild(QLabel, "accuracy_label").setText("0%")
            self.findChild(QLabel, "errors_label").setText("0")
            
        # Tiến độ
        total_chars = len(self.current_text)
        progress_text = f"{self.current_position}/{total_chars}"
        self.findChild(QLabel, "progress_label").setText(progress_text)
        
        # Progress bar
        progress_percent = int((self.current_position / total_chars) * 100)
        self.progress_bar.setValue(progress_percent)
        
    def update_timer(self):
        """Cập nhật timer"""
        if not self.is_playing:
            return
            
        self.elapsed_time += 1
        
        # Xử lý theo từng chế độ chơi
        if self.current_mode == "Đua thời gian":
            if self.elapsed_time >= self.time_limit:
                self.game_over("Hết giờ!")
                return
                
        elif self.current_mode == "Thử thách tốc độ":
            wpm = self.calculate_wpm()
            if wpm < self.target_wpm and self.elapsed_time > 10:  # Cho 10s khởi động
                self.lives -= 1
                if self.lives <= 0:
                    self.game_over(f"Không đạt tốc độ mục tiêu {self.target_wpm} WPM!")
                    return
                    
        elif self.current_mode == "Sinh tồn":
            if self.total_errors >= self.mistakes_allowed:
                self.game_over("Quá nhiều lỗi!")
                return
                
        self.update_stats()
        
    def calculate_wpm(self):
        """Tính tốc độ gõ WPM"""
        if self.elapsed_time > 0:
            total_chars = self.current_position
            return (total_chars / 5) / (self.elapsed_time / 60)
        return 0
        
    def game_over(self, message):
        """Kết thúc trò chơi"""
        self.is_playing = False
        self.timer.stop()
        QMessageBox.information(self, "Game Over", f"{message}\nĐiểm số: {self.score}")
        self.start_new_game()
        
    def complete_text(self):
        """Hoàn thành văn bản"""
        if not self.current_text:
            return
            
        # Dừng timer
        self.timer.stop()
        self.is_playing = False
        
        # Tính bonus điểm
        if self.combo >= 10:
            bonus = self.combo * 50
            self.score += bonus
            
        # Tăng level
        self.level += 1
        self.level_label.setText(f"🎯 Cấp độ: {self.level}")
        
        # Tải văn bản mới
        self.load_new_text()
        self.reset_game_state()
        
        # Enable input
        self.input_field.setEnabled(True)
        self.input_field.setFocus()
        
    def end_game(self):
        """Kết thúc game"""
        # Dừng timer
        self.timer.stop()
        self.is_playing = False
        
        # Disable input
        self.input_field.setEnabled(False)
        
        # Hiển thị kết quả
        self.show_game_over_result()
        
    def show_game_over_result(self):
        """Hiển thị kết quả game over"""
        msg = QMessageBox()
        msg.setWindowTitle("💀 Game Over!")
        msg.setWindowIcon(QIcon("icon.ico"))  # Thêm icon cho popup
        
        # Đánh giá kết quả
        if self.score >= 1000:
            rating = "🌟 Xuất sắc!"
        elif self.score >= 500:
            rating = "👍 Tốt!"
        elif self.score >= 200:
            rating = "👌 Khá!"
        else:
            rating = "💪 Tiếp tục luyện tập!"
            
        msg.setText(f"""
        <h3>{rating}</h3>
        <p><b>Điểm số:</b> {self.score}</p>
        <p><b>Cấp độ đạt được:</b> {self.level}</p>
        <p><b>Combo tối đa:</b> {self.max_combo}</p>
        <p><b>Thời gian chơi:</b> {self.elapsed_time // 60:02d}:{self.elapsed_time % 60:02d}</p>
        """)
        msg.setStandardButtons(QMessageBox.Ok)
        msg.exec()
        
        # Reset game
        self.start_new_game()
