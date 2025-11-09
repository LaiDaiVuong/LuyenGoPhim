#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module luyện gõ phím với các bài học từ cơ bản đến nâng cao
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QTextEdit, QLineEdit, QFrame, QGridLayout,
                             QProgressBar, QMessageBox, QSplitter, QSizePolicy,
                             QDialog, QScrollArea)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QFont, QTextCharFormat, QColor, QTextCursor

from lesson_selector import LessonSelector
from lesson_stats_popup import LessonStatsPopup
from data.lessons import get_lesson_by_id


class TypingPractice(QWidget):
    """Widget luyện gõ phím"""
    
    def __init__(self):
        super().__init__()
        self.current_lesson = None
        self.current_category_id = ""  # Khởi tạo category_id
        self.user_input = ""
        self.current_position = 0
        self.start_time = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_timer)
        self.elapsed_time = 0
        self.errors = 0
        self.is_typing = False
        
        self.setup_ui()
        self.connect_signals()
        
        # Tự động tải bài học đầu tiên sau khi giao diện đã được khởi tạo hoàn toàn
        QTimer.singleShot(100, self.load_first_lesson)
        
    def setup_ui(self):
        """Thiết lập giao diện hiện đại"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(15, 15, 15, 15)
        layout.setSpacing(15)
        
        # Header chỉ với tiêu đề
        self.create_header(layout)
        
        # Khu vực luyện tập chính (bao gồm lesson selector)
        self.create_practice_area(layout)
        
        # Thống kê và điều khiển
        self.create_stats_and_controls(layout)
        
    def create_header(self, parent_layout):
        """Tạo header với tiêu đề"""
        header_frame = QFrame()
        header_frame.setObjectName("practiceHeader")
        
        header_layout = QVBoxLayout(header_frame)
        header_layout.setContentsMargins(15, 15, 15, 15)
        header_layout.setSpacing(15)
        
        # Tiêu đề chính
        title_label = QLabel("📚 Luyện gõ phím")
        title_label.setObjectName("mainTitle")
        title_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(title_label)
        
        parent_layout.addWidget(header_frame)
        
    def create_practice_area(self, parent_layout):
        """Tạo khu vực luyện tập chính"""
        practice_frame = QFrame()
        practice_frame.setObjectName("practiceArea")
        practice_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        
        # Layout chính với sidebar bên trái
        main_practice_layout = QHBoxLayout(practice_frame)
        main_practice_layout.setContentsMargins(15, 15, 15, 15)  # Giảm margins
        main_practice_layout.setSpacing(15)  # Giảm spacing
        
        # Tạo và thêm lesson selector vào sidebar (bên trái)
        self.lesson_selector = LessonSelector()
        main_practice_layout.addWidget(self.lesson_selector)
        
        # Khu vực luyện tập chính (bên phải)
        practice_content = QFrame()
        practice_content.setObjectName("practiceContent")
        practice_content.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        
        practice_layout = QVBoxLayout(practice_content)
        practice_layout.setContentsMargins(0, 0, 0, 0)
        practice_layout.setSpacing(20)
        
        # Thông tin bài học hiện tại
        self.create_lesson_info(practice_layout)
        
        # Khu vực hiển thị văn bản
        self.create_text_display(practice_layout)
        
        # Khu vực nhập liệu
        self.create_input_area(practice_layout)
        
        # Khu vực gợi ý bàn tay (overlay, không ảnh hưởng layout)
        self.create_hand_guide_overlay(practice_content)
        
        main_practice_layout.addWidget(practice_content)
        # Đặt tỉ lệ nở ngang: giảm sidebar (0.5) và tăng nội dung chính (4.5)
        main_practice_layout.setStretch(0, 1)
        main_practice_layout.setStretch(1, 5)
        parent_layout.addWidget(practice_frame)
        
    def create_lesson_info(self, parent_layout):
        """Tạo thông tin bài học hiện tại"""
        info_frame = QFrame()
        info_frame.setObjectName("lessonInfo")
        info_frame.setFixedHeight(100)
        
        info_layout = QHBoxLayout(info_frame)
        info_layout.setContentsMargins(12, 8, 12, 8)
        info_layout.setSpacing(10)
        
        # Thông tin bài học
        self.lesson_info = QLabel("Chọn bài học để bắt đầu luyện tập")
        self.lesson_info.setObjectName("lessonInfoText")
        self.lesson_info.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        info_layout.addWidget(self.lesson_info)
        
        info_layout.addStretch()
        
        # Nút bắt đầu lại
        self.restart_btn = QPushButton("🔄 Bắt đầu lại")
        self.restart_btn.setObjectName("restartButton")
        self.restart_btn.setEnabled(False)
        info_layout.addWidget(self.restart_btn)
        
        # Nút hướng dẫn
        self.guide_btn = QPushButton("📖 Hướng dẫn")
        self.guide_btn.setObjectName("guideButton")
        info_layout.addWidget(self.guide_btn)
        
        parent_layout.addWidget(info_frame)
        
    def create_text_display(self, parent_layout):
        """Tạo khu vực hiển thị văn bản"""
        # Frame chứa text display
        text_frame = QFrame()
        text_frame.setObjectName("textSection")
        text_frame.setMinimumHeight(140)
        
        text_layout = QVBoxLayout(text_frame)
        text_layout.setContentsMargins(10, 8, 10, 8)
        
        # Label hướng dẫn
        instruction = QLabel("Gõ chính xác văn bản bên dưới:")
        instruction.setObjectName("statLabel")
        text_layout.addWidget(instruction)
        
        # Text display
        self.text_display = QTextEdit()
        self.text_display.setObjectName("lessonTextEdit")
        self.text_display.setReadOnly(True)
        font = QFont("Consolas")
        font.setPointSize(42)  # Tăng kích thước font
        font.setStyleStrategy(QFont.PreferAntialias)  # Làm mịn font
        self.text_display.setFont(font)
        self.text_display.setFixedHeight(180)  # Giảm chiều cao và cố định
        text_layout.addWidget(self.text_display)
        
        parent_layout.addWidget(text_frame)
        
    def create_hand_guide(self, parent_layout):
        """Tạo khu vực gợi ý bàn tay (deprecated - đã chuyển sang overlay)"""
        # Hàm này không còn sử dụng nữa, overlay được tạo trong create_hand_guide_overlay
        pass
        
    def create_hand_guide_overlay(self, parent_widget):
        """Tạo khu vực gợi ý bàn tay như overlay"""
        self.hand_frame = QFrame(parent_widget)  # Đặt parent để thành overlay
        self.hand_frame.setObjectName("handGuideSection")
        self.hand_frame.setFixedHeight(110)  # Tăng lên 110 (+30px)
        self.hand_frame.hide()  # Ẩn mặc định
        
        # Override showEvent để đảm bảo position đúng khi hiển thị
        def showEvent(event):
            QFrame.showEvent(self.hand_frame, event)
            QTimer.singleShot(10, self.position_hand_guide_overlay)
        self.hand_frame.showEvent = showEvent
        
        # Đặt position tuyệt đối để không ảnh hưởng layout - nền hoàn toàn trong suốt
        self.hand_frame.setStyleSheet("""
            QFrame#handGuideSection {
                background: transparent;
                border: none;
                margin: 0px;
            }
        """)
        
        hand_layout = QHBoxLayout(self.hand_frame)
        hand_layout.setContentsMargins(2, 2, 2, 2)
        hand_layout.setSpacing(15)
        
        # Sử dụng lại finger_key_mapping đã có
        if not hasattr(self, 'finger_key_mapping'):
            self.finger_key_mapping = {
                # Tay trái
                'q': 'left_pinky', 'a': 'left_pinky', 'z': 'left_pinky', '1': 'left_pinky', '`': 'left_pinky',
                'w': 'left_ring', 's': 'left_ring', 'x': 'left_ring', '2': 'left_ring',
                'e': 'left_middle', 'd': 'left_middle', 'c': 'left_middle', '3': 'left_middle',
                'r': 'left_index', 'f': 'left_index', 'v': 'left_index', 't': 'left_index', 'g': 'left_index', 'b': 'left_index', '4': 'left_index', '5': 'left_index',
                # Tay phải  
                'y': 'right_index', 'h': 'right_index', 'n': 'right_index', 'u': 'right_index', 'j': 'right_index', 'm': 'right_index', '6': 'right_index', '7': 'right_index',
                'i': 'right_middle', 'k': 'right_middle', ',': 'right_middle', '8': 'right_middle',
                'o': 'right_ring', 'l': 'right_ring', '.': 'right_ring', '9': 'right_ring',
                'p': 'right_pinky', ';': 'right_pinky', '/': 'right_pinky', '0': 'right_pinky', '[': 'right_pinky', ']': 'right_pinky', '\\': 'right_pinky', '\'': 'right_pinky',
                # Phím đặc biệt
                ' ': 'both_thumbs'
            }
        
        # Tay trái
        self.create_hand_display(hand_layout, "left", "🤚 TAY TRÁI")
        
        # Khoảng cách giữa 2 tay
        hand_layout.addStretch()
        
        # Tay phải  
        self.create_hand_display(hand_layout, "right", "🤚 TAY PHẢI")
        
        # Đặt vị trí overlay (sẽ được cập nhật khi hiển thị)
        # Gọi nhiều lần để đảm bảo vị trí chính xác
        QTimer.singleShot(100, self.position_hand_guide_overlay)
        QTimer.singleShot(300, self.position_hand_guide_overlay)
        QTimer.singleShot(500, self.position_hand_guide_overlay)
        
    def position_hand_guide_overlay(self):
        """Đặt vị trí cho hand guide overlay"""
        if hasattr(self, 'hand_frame') and self.hand_frame.parent():
            parent = self.hand_frame.parent()
            # Đảm bảo parent đã có kích thước
            if parent.width() <= 0 or parent.height() <= 0:
                return
                
            # Đặt ở giữa parent widget, dịch lên 50px so với vị trí cũ
            parent_rect = parent.rect()
            overlay_width = 550  # Chiều rộng nhỏ hơn
            overlay_height = 110   # Tăng chiều cao thêm 30px (từ 80 lên 110)
            
            # Tính toán vị trí chính giữa
            x = max(10, (parent_rect.width() - overlay_width) // 2)
            # Dịch lên thêm 10px: từ -200 thành -210
            y = max(240, parent_rect.height() - overlay_height - 210)  # Dịch lên thêm 10px
            
            self.hand_frame.setGeometry(x, y, overlay_width, overlay_height)
            self.hand_frame.raise_()  # Đưa lên trên cùng
        
    def create_hand_display(self, parent_layout, hand_side, title):
        """Tạo hiển thị một bàn tay"""
        hand_container = QFrame()
        hand_container.setObjectName("handContainer")
        
        container_layout = QVBoxLayout(hand_container)
        container_layout.setContentsMargins(5, 5, 5, 5)  # Giảm từ 10
        container_layout.setSpacing(2)  # Giảm xuống 2 để title gần với phím hơn
        
        # Tiêu đề
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setObjectName("handTitle")
        title_label.setStyleSheet("""
            QLabel {
                font-size: 12px;
                font-weight: bold;
                color: #2c3e50;
                margin-bottom: 0px;
                background: transparent;
            }
        """)
        container_layout.addWidget(title_label)
        
        # Container cho các ngón tay
        fingers_frame = QFrame()
        fingers_frame.setStyleSheet("QFrame { background: transparent; border: none; }")
        fingers_layout = QHBoxLayout(fingers_frame)
        fingers_layout.setSpacing(3)  # Giảm từ 5 xuống 3
        fingers_layout.setContentsMargins(0, 0, 0, 0)
        
        # Tạo các ngón tay
        finger_names = ['pinky', 'ring', 'middle', 'index', 'thumb'] if hand_side == 'left' else ['thumb', 'index', 'middle', 'ring', 'pinky']
        finger_labels = ['Út', 'Áp út', 'Giữa', 'Trỏ', 'Cái'] if hand_side == 'left' else ['Cái', 'Trỏ', 'Giữa', 'Áp út', 'Út']
        
        for i, (finger_name, finger_label) in enumerate(zip(finger_names, finger_labels)):
            finger_widget = self.create_finger_widget(hand_side, finger_name, finger_label)
            fingers_layout.addWidget(finger_widget)
            
            # Lưu reference để có thể thay đổi màu sau
            setattr(self, f"{hand_side}_{finger_name}_widget", finger_widget)
        
        container_layout.addWidget(fingers_frame)
        parent_layout.addWidget(hand_container)
        
    def create_finger_widget(self, hand_side, finger_name, finger_label):
        """Tạo widget cho một ngón tay"""
        finger_frame = QFrame()
        finger_frame.setObjectName(f"{hand_side}_{finger_name}")
        finger_frame.setFixedSize(28, 45)  # Giảm từ 35x60 xuống 28x45
        finger_frame.setStyleSheet("QFrame { background: transparent; border: none; }")
        
        finger_layout = QVBoxLayout(finger_frame)
        finger_layout.setContentsMargins(1, 1, 1, 1)  # Giảm margin hơn nữa
        finger_layout.setSpacing(1)  # Giảm spacing hơn nữa
        
        # Hình ngón tay với icon đơn giản
        finger_visual = QLabel("●")  # Sử dụng ký tự dot đơn giản
        finger_visual.setAlignment(Qt.AlignCenter)
        finger_visual.setStyleSheet("""
            QLabel {
                font-size: 14px;
                font-weight: bold;
                border: 2px solid #34495e;
                border-radius: 8px;
                background: rgba(52, 73, 94, 0.1);
                padding: 2px;
                color: #34495e;
                min-height: 20px;
            }
        """)
        finger_layout.addWidget(finger_visual)
        
        # Tên ngón
        finger_name_label = QLabel(finger_label)
        finger_name_label.setAlignment(Qt.AlignCenter)
        finger_name_label.setStyleSheet("""
            QLabel {
                font-size: 9px;
                font-weight: bold;
                color: #2c3e50;
                background: transparent;
                border: none;
            }
        """)
        finger_layout.addWidget(finger_name_label)
        
        # Lưu reference đến visual element để thay đổi màu
        finger_frame.visual_element = finger_visual
        
        return finger_frame
        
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
        self.input_field = QTextEdit()  # Thay đổi từ QLineEdit sang QTextEdit
        self.input_field.setObjectName("inputField")
        font = QFont("Consolas")
        font.setPointSize(42)
        font.setStyleStrategy(QFont.PreferAntialias)
        self.input_field.setFont(font)
        self.input_field.setFixedHeight(400)  # Tăng chiều cao gấp đôi và cố định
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
        
        # Thống kê
        self.create_stat_item(stats_layout, 0, 0, "⏱️ Thời gian", "00:00", "time_label")
        self.create_stat_item(stats_layout, 0, 1, "📊 Tốc độ (WPM)", "0", "wpm_label")
        self.create_stat_item(stats_layout, 0, 2, "✅ Độ chính xác", "0%", "accuracy_label")
        self.create_stat_item(stats_layout, 0, 3, "📝 Tiến độ", "0/0", "progress_label")
        
        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("progressBar")
        stats_layout.addWidget(self.progress_bar, 1, 0, 1, 4)
        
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
        # Kết nối lesson selector (sẽ được kết nối sau khi tạo)
        if hasattr(self, 'lesson_selector'):
            self.lesson_selector.lesson_selected.connect(self.load_lesson)
        
        # Kết nối input field - sử dụng textChanged cho QTextEdit
        self.input_field.textChanged.connect(self.on_text_changed)
        
        # Kết nối nút restart
        self.restart_btn.clicked.connect(self.restart_lesson)
        
        # Kết nối nút hướng dẫn
        self.guide_btn.clicked.connect(self.show_typing_guide)
        
    def load_first_lesson(self):
        """Tự động tải bài học đầu tiên"""
        if hasattr(self, 'lesson_selector'):
            first_lesson = self.lesson_selector.get_first_lesson_id()
            if first_lesson:
                self.load_lesson(first_lesson)
        
    def load_lesson(self, lesson_id):
        """Tải bài học"""
        self.current_lesson = get_lesson_by_id(lesson_id)
        if not self.current_lesson:
            return
            
        # Cập nhật thông tin bài học: hiển thị Danh mục - Tên bài
        category_name = ""
        self.current_category_id = ""  # Thêm để lưu category_id
        try:
            from data.lessons import LESSON_STRUCTURE
            for cid, cdata in LESSON_STRUCTURE.items():
                for lesson in cdata.get('lessons', []):
                    if lesson.get('id') == self.current_lesson['id']:
                        category_name = cdata.get('name', '')
                        self.current_category_id = cid  # Lưu category_id
                        raise StopIteration
        except StopIteration:
            pass
        header_text = self.current_lesson['name']
        if category_name:
            header_text = f"{category_name} - {self.current_lesson['name']}"
        self.lesson_info.setText(f"📖 {header_text}")
        
        # Hiển thị văn bản
        self.display_text()
        
        # Reset trạng thái
        self.reset_lesson_state()
        
        # Ẩn gợi ý ngón tay cho phần luyện gõ tiếng Việt (cả có dấu và không dấu)
        if hasattr(self, 'hand_frame'):
            if self.current_category_id in ["vietnamese_with_tones", "vietnamese_no_tone"]:
                self.hand_frame.hide()
            else:
                self.hand_frame.show()

        # Enable input
        self.input_field.setEnabled(True)
        self.input_field.setFocus()
        
    def display_text(self):
        """Hiển thị văn bản bài học"""
        if not self.current_lesson:
            return
            
        text = self.current_lesson['text']
        self.text_display.clear()
        
        # Tạo format cho văn bản
        cursor = self.text_display.textCursor()
        cursor.insertText(text)
        
        # Đặt cursor về đầu
        cursor.setPosition(0)
        self.text_display.setTextCursor(cursor)
        
    def reset_lesson_state(self):
        """Reset trạng thái bài học"""
        self.user_input = ""
        self.current_position = 0
        self.elapsed_time = 0
        self.start_time = None
        
        # Reset input field
        self.input_field.clear()
        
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
        if not self.current_lesson:
            return
            
        text = self.input_field.toPlainText()
        
        # Bắt đầu timer nếu chưa bắt đầu
        if not self.is_typing and text:
            self.is_typing = True
            # Đếm theo giây chuẩn, cập nhật mỗi 1000ms
            self.timer.start(1000)
            
        self.user_input = text
        self.current_position = len(text)
        
        # Đếm lỗi
        self.count_errors()
        
        # Cập nhật hiển thị
        self.highlight_text()
        self.update_stats()
        self.update_hand_guide()  # Thêm dòng này
        
        # Kiểm tra hoàn thành
        if len(text) >= len(self.current_lesson['text']):
            self.check_completion()
            
    def count_errors(self):
        """Đếm số lỗi gõ"""
        if not self.current_lesson:
            return
            
        text = self.current_lesson['text']
        user_text = self.user_input
        
        errors = 0
        for i in range(min(len(user_text), len(text))):
            if user_text[i] != text[i]:
                errors += 1
                
        self.errors = errors
            
    def highlight_text(self):
        """Đánh dấu văn bản đã gõ"""
        if not self.current_lesson:
            return
            
        text = self.current_lesson['text']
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
        if not self.current_lesson:
            return
            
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
            for i in range(min(self.current_position, len(self.current_lesson['text']))):
                if i < len(self.user_input) and self.user_input[i] == self.current_lesson['text'][i]:
                    correct_chars += 1
                    
            accuracy = int((correct_chars / self.current_position) * 100)
            self.findChild(QLabel, "accuracy_label").setText(f"{accuracy}%")
        else:
            self.findChild(QLabel, "accuracy_label").setText("0%")
            
        # Tiến độ
        total_chars = len(self.current_lesson['text'])
        progress_text = f"{self.current_position}/{total_chars}"
        self.findChild(QLabel, "progress_label").setText(progress_text)
        
        # Progress bar
        progress_percent = int((self.current_position / total_chars) * 100)
        self.progress_bar.setValue(progress_percent)
        
    def update_timer(self):
        """Cập nhật timer"""
        self.elapsed_time += 1
        self.update_stats()
        
    def check_completion(self):
        """Kiểm tra hoàn thành bài học"""
        if not self.current_lesson:
            return
            
        text = self.current_lesson['text']
        user_text = self.user_input
        
        if len(user_text) >= len(text):
            # Dừng timer
            self.timer.stop()
            self.is_typing = False
            
            # Tính toán kết quả cuối cùng
            correct_chars = 0
            for i in range(len(text)):
                if i < len(user_text) and user_text[i] == text[i]:
                    correct_chars += 1
                    
            accuracy = (correct_chars / len(text)) * 100
            wpm = int((len(text) / 5) * (60 / max(self.elapsed_time, 1)))
            
            # Đánh dấu hoàn thành
            self.lesson_selector.mark_lesson_completed(
                self.current_lesson['id'], accuracy, wpm
            )
            
            # Hiển thị popup thống kê
            self.show_lesson_stats_popup(accuracy, wpm)
            
    def show_lesson_stats_popup(self, accuracy, wpm):
        """Hiển thị popup thống kê bài học"""
        time_text = f"{self.elapsed_time // 60:02d}:{self.elapsed_time % 60:02d}"
        
        # Tạo và cấu hình popup
        popup = LessonStatsPopup(
            self.current_lesson['name'],
            accuracy,
            wpm,
            time_text,
            self.errors,
            self
        )
        
        # Khi nhấn nút "Bài tiếp theo"
        def on_next_clicked():
            popup.close()  # Đóng popup
            next_lesson = self.lesson_selector.get_next_lesson()
            if next_lesson:
                self.lesson_selector.on_lesson_button_clicked(next_lesson)  # Chọn bài tiếp theo
                self.load_lesson(next_lesson)  # Tải bài tiếp theo
            
        # Khi nhấn nút "Thử lại"
        def on_retry_clicked():
            popup.close()  # Đóng popup
            self.restart_lesson()
        
        # Kết nối signals với hàm xử lý mới
        popup.next_lesson_requested.connect(on_next_clicked)
        popup.retry_lesson_requested.connect(on_retry_clicked)
        
        # Hiển thị popup và đợi kết quả
        popup.exec_()
        
    def load_next_lesson(self):
        """Tải bài học tiếp theo"""
        next_lesson_id = self.lesson_selector.get_next_lesson()
        if next_lesson_id:
            self.load_lesson(next_lesson_id)
        else:
            # Không có bài tiếp theo, hiển thị thông báo
            QMessageBox.information(
                self,
                "Hoàn thành danh mục",
                "Chúc mừng! Bạn đã hoàn thành tất cả bài học trong danh mục này!"
            )
        
    def restart_lesson(self):
        """Bắt đầu lại bài học"""
        if self.current_lesson:
            self.load_lesson(self.current_lesson['id'])
    
    def update_hand_guide(self):
        """Cập nhật gợi ý bàn tay dựa trên ký tự tiếp theo cần gõ"""
        if not self.current_lesson:
            return
            
        # Ẩn gợi ý cho phần luyện gõ tiếng Việt (cả có dấu và không dấu)
        should_show_guide = getattr(self, 'current_category_id', '') not in ["vietnamese_with_tones", "vietnamese_no_tone"]
        
        if hasattr(self, 'hand_frame'):
            if should_show_guide:
                # Đảm bảo position chính xác trước khi show
                self.position_hand_guide_overlay()
                QTimer.singleShot(50, self.position_hand_guide_overlay)  # Gọi lại để đảm bảo
                self.hand_frame.show()
            else:
                self.hand_frame.hide()
                return
                
        if not should_show_guide:
            return
            
        # Reset tất cả ngón tay về trạng thái bình thường
        self.reset_all_fingers()
        
        # Lấy ký tự tiếp theo cần gõ
        lesson_text = self.current_lesson['text']
        current_pos = len(self.user_input)
        
        if current_pos < len(lesson_text):
            next_char = lesson_text[current_pos].lower()
            
            # Tô sáng ngón tay tương ứng
            if next_char in self.finger_key_mapping:
                finger_name = self.finger_key_mapping[next_char]
                self.highlight_finger(finger_name, next_char)
    
    def reset_all_fingers(self):
        """Reset tất cả ngón tay về trạng thái bình thường"""
        fingers = [
            'left_pinky', 'left_ring', 'left_middle', 'left_index', 'left_thumb',
            'right_thumb', 'right_index', 'right_middle', 'right_ring', 'right_pinky'
        ]
        
        for finger in fingers:
            if hasattr(self, f"{finger}_widget"):
                widget = getattr(self, f"{finger}_widget")
                if hasattr(widget, 'visual_element'):
                    widget.visual_element.setStyleSheet("""
                        QLabel {
                            font-size: 14px;
                            font-weight: bold;
                            border: 2px solid #34495e;
                            border-radius: 8px;
                            background: rgba(52, 73, 94, 0.1);
                            padding: 2px;
                            color: #34495e;
                            min-height: 20px;
                        }
                    """)
                    widget.visual_element.setText("●")
    
    def highlight_finger(self, finger_name, char):
        """Tô sáng ngón tay được chỉ định"""
        if finger_name == 'both_thumbs':
            # Tô sáng cả 2 ngón cái cho phím space
            for thumb in ['left_thumb', 'right_thumb']:
                if hasattr(self, f"{thumb}_widget"):
                    widget = getattr(self, f"{thumb}_widget")
                    if hasattr(widget, 'visual_element'):
                        widget.visual_element.setStyleSheet("""
                            QLabel {
                                font-size: 14px;
                                border: 2px solid #3498db;
                                border-radius: 8px;
                                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                                          stop:0 #74b9ff, stop:0.5 #0984e3, stop:1 #2d3436);
                                padding: 2px;
                                color: white;
                                font-weight: bold;
                                min-height: 20px;
                            }
                        """)
                        widget.visual_element.setText('⎵')  # Hiển thị ký tự Space đẹp
        else:
            # Tô sáng ngón tay cụ thể
            if hasattr(self, f"{finger_name}_widget"):
                widget = getattr(self, f"{finger_name}_widget")
                if hasattr(widget, 'visual_element'):
                    # Chọn màu gradient dựa trên ngón tay
                    color_gradients = {
                        'left_pinky': 'stop:0 #ff7675, stop:0.5 #e17055, stop:1 #d63031',    # Đỏ gradient
                        'left_ring': 'stop:0 #fdcb6e, stop:0.5 #f39c12, stop:1 #e67e22',     # Cam gradient
                        'left_middle': 'stop:0 #ffeaa7, stop:0.5 #fdcb6e, stop:1 #f39c12',   # Vàng gradient
                        'left_index': 'stop:0 #55efc4, stop:0.5 #00b894, stop:1 #00a085',    # Xanh lá gradient
                        'left_thumb': 'stop:0 #74b9ff, stop:0.5 #0984e3, stop:1 #2d3436',    # Xanh dương gradient
                        'right_thumb': 'stop:0 #74b9ff, stop:0.5 #0984e3, stop:1 #2d3436',   # Xanh dương gradient
                        'right_index': 'stop:0 #55efc4, stop:0.5 #00b894, stop:1 #00a085',   # Xanh lá gradient
                        'right_middle': 'stop:0 #ffeaa7, stop:0.5 #fdcb6e, stop:1 #f39c12',  # Vàng gradient
                        'right_ring': 'stop:0 #fdcb6e, stop:0.5 #f39c12, stop:1 #e67e22',    # Cam gradient
                        'right_pinky': 'stop:0 #ff7675, stop:0.5 #e17055, stop:1 #d63031'    # Đỏ gradient
                    }
                    
                    # Chọn emoji ngón tay khác nhau
                    finger_emojis = {
                        'left_pinky': '🤙', 'left_ring': '💍', 'left_middle': '🖕', 'left_index': '👉', 'left_thumb': '👍',
                        'right_thumb': '👍', 'right_index': '👈', 'right_middle': '🖕', 'right_ring': '💍', 'right_pinky': '🤙'
                    }
                    
                    gradient = color_gradients.get(finger_name, 'stop:0 #74b9ff, stop:0.5 #0984e3, stop:1 #2d3436')
                    emoji = finger_emojis.get(finger_name, '👆')
                    
                    widget.visual_element.setStyleSheet(f"""
                        QLabel {{
                            font-size: 14px;
                            border: 2px solid #2d3436;
                            border-radius: 8px;
                            background: qlineargradient(x1:0, y1:0, x2:0, y2:1, {gradient});
                            padding: 2px;
                            color: white;
                            font-weight: bold;
                            min-height: 20px;
                        }}
                    """)
                    
                    # Hiển thị ký tự cần gõ
                    if char == ' ':
                        widget.visual_element.setText('⎵')  # Space hiển thị ký tự đẹp
                    else:
                        widget.visual_element.setText(char.upper())  # Hiển thị ký tự
    
    def show_typing_guide(self):
        """Hiển thị popup hướng dẫn gõ phím 10 ngón"""
        guide_dialog = TypingGuideDialog(self)
        guide_dialog.exec_()


class TypingGuideDialog(QDialog):
    """Dialog hướng dẫn đặt tay và gõ phím 10 ngón"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("📖 Hướng dẫn gõ phím 10 ngón")
        self.setModal(True)
        self.resize(1000, 750)  # Tăng kích thước từ 800x600 lên 1000x750
        self.init_ui()
    
    def init_ui(self):
        """Khởi tạo giao diện"""
        layout = QVBoxLayout(self)
        layout.setSpacing(20)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Tiêu đề
        title = QLabel("📖 Hướng dẫn gõ phím 10 ngón chuẩn")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            QLabel {
                font-size: 24px;
                font-weight: bold;
                color: #2c3e50;
                margin-bottom: 20px;
            }
        """)
        layout.addWidget(title)
        
        # Scroll area cho nội dung
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        
        # Widget chứa nội dung
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setSpacing(20)
        
        # Phần 1: Minh họa bàn phím với màu sắc
        self.add_keyboard_layout_section(content_layout)
        
        # Phần 2: Vị trí đặt tay chi tiết
        self.add_hand_position_section(content_layout)
        
        # Phần 4: Hướng dẫn cơ bản
        self.add_basic_instructions(content_layout)
        
        # Phần 5: Mẹo luyện tập
        self.add_practice_tips(content_layout)
        
        scroll_area.setWidget(content_widget)
        layout.addWidget(scroll_area)
        
        # Nút đóng
        close_btn = QPushButton("✅ Đã hiểu")
        close_btn.clicked.connect(self.accept)
        close_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border: none;
                padding: 12px 30px;
                font-size: 16px;
                font-weight: bold;
                border-radius: 8px;
            }
            QPushButton:hover {
                background-color: #2ecc71;
            }
        """)
        layout.addWidget(close_btn, alignment=Qt.AlignCenter)
    
    def add_keyboard_layout_section(self, layout):
        """Thêm phần hướng dẫn vị trí đặt tay"""
        section_frame = QFrame()
        section_frame.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border: 1px solid #dee2e6;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        section_layout = QVBoxLayout(section_frame)
        
        # Tiêu đề phần
        section_title = QLabel("👐 Vị trí đặt tay chuẩn")
        section_title.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #495057;
                margin-bottom: 10px;
            }
        """)
        section_layout.addWidget(section_title)
        
        # Nội dung
        hand_position_text = """
<div style="font-size: 14px; line-height: 1.6;">
<p><strong>🤚 Tay trái:</strong></p>
<ul>
<li><strong>Ngón út:</strong> Phím A</li>
<li><strong>Ngón áp út:</strong> Phím S</li>
<li><strong>Ngón giữa:</strong> Phím D</li>
<li><strong>Ngón trỏ:</strong> Phím F</li>
<li><strong>Ngón cái:</strong> Phím Space (bên trái)</li>
</ul>

<p><strong>🤚 Tay phải:</strong></p>
<ul>
<li><strong>Ngón trỏ:</strong> Phím J</li>
<li><strong>Ngón giữa:</strong> Phím K</li>
<li><strong>Ngón áp út:</strong> Phím L</li>
<li><strong>Ngón út:</strong> Phím ; (semicolon)</li>
<li><strong>Ngón cái:</strong> Phím Space (bên phải)</li>
</ul>

<p><strong>💡 Lưu ý:</strong> Các phím F và J thường có gờ nổi để bạn định vị không cần nhìn.</p>
</div>
        """
        
        hand_label = QLabel(hand_position_text)
        hand_label.setWordWrap(True)
        hand_label.setStyleSheet("font-size: 14px; color: #343a40;")
        section_layout.addWidget(hand_label)
        
        layout.addWidget(section_frame)
    
    def add_keyboard_layout_section(self, layout):
        """Thêm phần minh họa bàn phím"""
        section_frame = QFrame()
        section_frame.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border: 1px solid #dee2e6;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        section_layout = QVBoxLayout(section_frame)
        
        # Tiêu đề phần
        section_title = QLabel("⌨️ Sơ đồ bàn phím 10 ngón")
        section_title.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #495057;
                margin-bottom: 10px;
            }
        """)
        section_layout.addWidget(section_title)
        
        # Tạo sơ đồ bàn phím
        keyboard_widget = self.create_keyboard_diagram()
        section_layout.addWidget(keyboard_widget)
        
        layout.addWidget(section_frame)
    
    def add_hand_position_section(self, layout):
        """Thêm phần hướng dẫn vị trí đặt tay"""
        section_frame = QFrame()
        section_frame.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border: 1px solid #dee2e6;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        section_layout = QVBoxLayout(section_frame)
        
        # Tiêu đề phần
        section_title = QLabel("👐 Vị trí đặt tay chuẩn")
        section_title.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #495057;
                margin-bottom: 10px;
            }
        """)
        section_layout.addWidget(section_title)
        
        # Nội dung
        hand_position_text = """
<div style="font-size: 14px; line-height: 1.6;">
<p><strong>🤚 Tay trái:</strong></p>
<ul>
<li><strong>Ngón út:</strong> Phím A</li>
<li><strong>Ngón áp út:</strong> Phím S</li>
<li><strong>Ngón giữa:</strong> Phím D</li>
<li><strong>Ngón trỏ:</strong> Phím F</li>
<li><strong>Ngón cái:</strong> Phím Space (bên trái)</li>
</ul>

<p><strong>🤚 Tay phải:</strong></p>
<ul>
<li><strong>Ngón trỏ:</strong> Phím J</li>
<li><strong>Ngón giữa:</strong> Phím K</li>
<li><strong>Ngón áp út:</strong> Phím L</li>
<li><strong>Ngón út:</strong> Phím ; (semicolon)</li>
<li><strong>Ngón cái:</strong> Phím Space (bên phải)</li>
</ul>

<p><strong>💡 Lưu ý:</strong> Các phím F và J thường có gờ nổi để bạn định vị không cần nhìn.</p>
</div>
        """
        
        hand_label = QLabel(hand_position_text)
        hand_label.setWordWrap(True)
        hand_label.setStyleSheet("font-size: 14px; color: #343a40;")
        section_layout.addWidget(hand_label)
        
        layout.addWidget(section_frame)
    
    def create_keyboard_diagram(self):
        """Tạo sơ đồ bàn phím với màu sắc theo ngón tay"""
        keyboard_frame = QFrame()
        keyboard_layout = QVBoxLayout(keyboard_frame)
        keyboard_layout.setSpacing(5)
        
        # Màu cho từng ngón tay
        finger_colors = {
            'pinky_left': '#ff6b6b',     # Ngón út trái - đỏ
            'ring_left': '#ffa500',       # Ngón áp út trái - cam  
            'middle_left': '#ffd93d',     # Ngón giữa trái - vàng
            'index_left': '#6bcf7f',      # Ngón trỏ trái - xanh lá
            'index_right': '#4ecdc4',     # Ngón trỏ phải - xanh ngọc
            'middle_right': '#45b7d1',    # Ngón giữa phải - xanh dương
            'ring_right': '#96ceb4',      # Ngón áp út phải - xanh lá nhạt
            'pinky_right': '#dda0dd',     # Ngón út phải - tím
            'thumb': '#95a5a6'            # Ngón cái - xám
        }
        
        # Dãy phím số
        number_row = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
        number_fingers = ['pinky_left', 'ring_left', 'middle_left', 'index_left', 'index_left', 
                         'index_right', 'index_right', 'middle_right', 'ring_right', 'pinky_right']
        
        # Dãy phím chữ cái hàng trên
        top_row = ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P']
        top_fingers = ['pinky_left', 'ring_left', 'middle_left', 'index_left', 'index_left',
                      'index_right', 'index_right', 'middle_right', 'ring_right', 'pinky_right']
        
        # Dãy phím home row (hàng chính)
        home_row = ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', ';']
        home_fingers = ['pinky_left', 'ring_left', 'middle_left', 'index_left', 'index_left',
                       'index_right', 'index_right', 'middle_right', 'ring_right', 'pinky_right']
        
        # Dãy phím hàng dưới
        bottom_row = ['Z', 'X', 'C', 'V', 'B', 'N', 'M', ',', '.', '/']
        bottom_fingers = ['pinky_left', 'ring_left', 'middle_left', 'index_left', 'index_left',
                         'index_right', 'index_right', 'middle_right', 'ring_right', 'pinky_right']
        
        # Tạo các dãy phím
        rows = [
            (number_row, number_fingers, "Dãy số"),
            (top_row, top_fingers, "Dãy trên"),
            (home_row, home_fingers, "Dãy chính (Home Row)"),
            (bottom_row, bottom_fingers, "Dãy dưới")
        ]
        
        for row_keys, row_fingers, row_name in rows:
            # Label tên dãy
            row_label = QLabel(row_name)
            row_label.setStyleSheet("font-weight: bold; color: #495057; margin-top: 10px;")
            keyboard_layout.addWidget(row_label)
            
            # Layout cho dãy phím
            row_layout = QHBoxLayout()
            row_layout.setSpacing(2)
            
            for key, finger in zip(row_keys, row_fingers):
                key_btn = QPushButton(key)
                key_btn.setFixedSize(40, 40)
                key_btn.setStyleSheet(f"""
                    QPushButton {{
                        background-color: {finger_colors[finger]};
                        border: 1px solid #333;
                        border-radius: 4px;
                        font-weight: bold;
                        font-size: 12px;
                        color: white;
                    }}
                """)
                row_layout.addWidget(key_btn)
            
            keyboard_layout.addLayout(row_layout)
        
        # Phím Space
        space_layout = QHBoxLayout()
        space_btn = QPushButton("SPACE")
        space_btn.setFixedSize(200, 40)
        space_btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {finger_colors['thumb']};
                border: 1px solid #333;
                border-radius: 4px;
                font-weight: bold;
                font-size: 12px;
                color: white;
            }}
        """)
        space_layout.addStretch()
        space_layout.addWidget(space_btn)
        space_layout.addStretch()
        keyboard_layout.addLayout(space_layout)
        
        # Chú thích màu sắc
        legend_layout = QHBoxLayout()
        legend_layout.addWidget(QLabel("Chú thích màu sắc:"))
        
        legend_items = [
            ("Út trái", finger_colors['pinky_left']),
            ("Áp út trái", finger_colors['ring_left']),
            ("Giữa trái", finger_colors['middle_left']),
            ("Trỏ trái", finger_colors['index_left']),
            ("Trỏ phải", finger_colors['index_right']),
            ("Giữa phải", finger_colors['middle_right']),
            ("Áp út phải", finger_colors['ring_right']),
            ("Út phải", finger_colors['pinky_right'])
        ]
        
        for name, color in legend_items:
            legend_label = QLabel(name)
            legend_label.setStyleSheet(f"""
                QLabel {{
                    background-color: {color};
                    color: white;
                    padding: 2px 6px;
                    border-radius: 3px;
                    font-size: 10px;
                    font-weight: bold;
                    margin: 2px;
                }}
            """)
            legend_layout.addWidget(legend_label)
        
        legend_layout.addStretch()
        keyboard_layout.addLayout(legend_layout)
        
        return keyboard_frame
    
    def add_basic_instructions(self, layout):
        """Thêm hướng dẫn cơ bản"""
        section_frame = QFrame()
        section_frame.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border: 1px solid #dee2e6;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        section_layout = QVBoxLayout(section_frame)
        
        section_title = QLabel("📋 Hướng dẫn cơ bản")
        section_title.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #495057;
                margin-bottom: 10px;
            }
        """)
        section_layout.addWidget(section_title)
        
        instructions_text = """
<div style="font-size: 14px; line-height: 1.6;">
<ol>
<li><strong>Tư thế ngồi:</strong> Ngồi thẳng, chân đặt phẳng xuống sàn, tay để thoải mái.</li>
<li><strong>Vị trí tay:</strong> Đặt 8 ngón tay lên home row (ASDF - JKL;), ngón cái lên Space.</li>
<li><strong>Không nhìn bàn phím:</strong> Tập trung vào màn hình, dùng cảm giác để định vị phím.</li>
<li><strong>Gõ nhẹ:</strong> Chỉ cần nhấn đủ để kích hoạt phím, không cần dùng lực mạnh.</li>
<li><strong>Nhịp điệu đều:</strong> Giữ nhịp gõ đều đặn, không vội vàng.</li>
<li><strong>Trở về home row:</strong> Sau khi gõ phím nào đó, luôn đưa ngón tay về vị trí ban đầu.</li>
</ol>
</div>
        """
        
        instructions_label = QLabel(instructions_text)
        instructions_label.setWordWrap(True)
        instructions_label.setStyleSheet("color: #343a40;")
        section_layout.addWidget(instructions_label)
        
        layout.addWidget(section_frame)
    
    def add_practice_tips(self, layout):
        """Thêm mẹo luyện tập"""
        section_frame = QFrame()
        section_frame.setStyleSheet("""
            QFrame {
                background-color: #e8f5e8;
                border: 1px solid #c3e6c3;
                border-radius: 8px;
                padding: 15px;
            }
        """)
        section_layout = QVBoxLayout(section_frame)
        
        section_title = QLabel("💡 Mẹo luyện tập hiệu quả")
        section_title.setStyleSheet("""
            QLabel {
                font-size: 18px;
                font-weight: bold;
                color: #2d5a2d;
                margin-bottom: 10px;
            }
        """)
        section_layout.addWidget(section_title)
        
        tips_text = """
<div style="font-size: 14px; line-height: 1.6; color: #2d5a2d;">
<ul>
<li><strong>🕐 Luyện tập đều đặn:</strong> 15-30 phút mỗi ngày thay vì luyện lâu một lần.</li>
<li><strong>🎯 Ưu tiên độ chính xác:</strong> Gõ chậm nhưng đúng, tốc độ sẽ tự nhiên tăng theo.</li>
<li><strong>🔄 Lặp lại:</strong> Luyện tập các ký tự khó nhiều lần để tạo muscle memory.</li>
<li><strong>📊 Theo dõi tiến độ:</strong> Ghi chú tốc độ và độ chính xác để cải thiện.</li>
<li><strong>💪 Nghỉ ngơi:</strong> Nghỉ 5-10 phút sau mỗi 30 phút luyện tập.</li>
<li><strong>🎵 Nghe nhạc:</strong> Nhạc nhẹ có thể giúp giữ nhịp điệu gõ phím.</li>
</ul>
</div>
        """
        
        tips_label = QLabel(tips_text)
        tips_label.setWordWrap(True)
        section_layout.addWidget(tips_label)
        
        layout.addWidget(section_frame)
    
    def resizeEvent(self, event):
        """Xử lý khi resize window"""
        super().resizeEvent(event)
        # Cập nhật vị trí overlay khi resize
        if hasattr(self, 'hand_frame') and self.hand_frame.isVisible():
            QTimer.singleShot(50, self.position_hand_guide_overlay)  # Delay nhỏ để đảm bảo layout đã update
