#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module quản lý các bài học luyện gõ phím
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                             QLabel, QGridLayout, QFrame, QProgressBar, QScrollArea)
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

from data.lessons import LESSON_STRUCTURE, get_lesson_by_id, get_category_by_id


class LessonManager(QWidget):
    """Widget quản lý và hiển thị các bài học"""
    
    lesson_selected = pyqtSignal(str)  # Signal khi chọn bài học
    
    def __init__(self):
        super().__init__()
        self.current_category = None
        self.current_lesson = None
        self.lesson_progress = {}  # Lưu tiến độ của từng bài học
        self.setup_ui()
        self.load_lessons()
        
    def setup_ui(self):
        """Thiết lập giao diện"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Tiêu đề
        title = QLabel("📚 Quản lý bài học")
        title.setObjectName("pageTitle")
        layout.addWidget(title)
        
        # Layout chính
        main_layout = QHBoxLayout()
        main_layout.setSpacing(20)
        
        # Sidebar danh mục
        self.create_category_sidebar(main_layout)
        
        # Khu vực bài học
        self.create_lesson_area(main_layout)
        
        layout.addLayout(main_layout)
        
    def create_category_sidebar(self, parent_layout):
        """Tạo sidebar danh mục bài học"""
        sidebar = QFrame()
        sidebar.setFixedWidth(250)
        sidebar.setObjectName("sidebar")
        
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(8, 8, 8, 8)
        sidebar_layout.setSpacing(6)
        
        # Tiêu đề sidebar
        sidebar_title = QLabel("Danh mục bài học")
        sidebar_title.setObjectName("title-medium")
        sidebar_layout.addWidget(sidebar_title)
        
        # Scroll area cho danh mục
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        
        scroll_widget = QWidget()
        self.category_layout = QVBoxLayout(scroll_widget)
        self.category_layout.setSpacing(4)
        
        scroll_area.setWidget(scroll_widget)
        sidebar_layout.addWidget(scroll_area)
        
        parent_layout.addWidget(sidebar)
        
    def create_lesson_area(self, parent_layout):
        """Tạo khu vực hiển thị bài học"""
        lesson_frame = QFrame()
        lesson_frame.setObjectName("contentArea")
        
        lesson_layout = QVBoxLayout(lesson_frame)
        lesson_layout.setContentsMargins(10, 10, 10, 10)
        lesson_layout.setSpacing(8)
        
        # Header
        header_layout = QHBoxLayout()
        
        self.category_title = QLabel("Chọn danh mục bài học")
        self.category_title.setObjectName("title-large")
        header_layout.addWidget(self.category_title)
        
        header_layout.addStretch()
        
        # Thống kê tiến độ
        self.progress_label = QLabel("Tiến độ: 0/0")
        self.progress_label.setObjectName("statLabel")
        header_layout.addWidget(self.progress_label)
        
        lesson_layout.addLayout(header_layout)
        
        # Progress bar tổng thể
        self.overall_progress = QProgressBar()
        self.overall_progress.setObjectName("progressBar")
        lesson_layout.addWidget(self.overall_progress)
        
        # Scroll area cho bài học
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        
        self.lesson_widget = QWidget()
        self.lesson_layout = QGridLayout(self.lesson_widget)
        self.lesson_layout.setSpacing(8)
        
        scroll_area.setWidget(self.lesson_widget)
        lesson_layout.addWidget(scroll_area)
        
        parent_layout.addWidget(lesson_frame)
        
    def load_lessons(self):
        """Tải danh sách bài học"""
        # Tạo buttons cho từng danh mục
        for category_id, category_data in LESSON_STRUCTURE.items():
            self.create_category_button(category_id, category_data)
            
        # Hiển thị danh mục đầu tiên
        if LESSON_STRUCTURE:
            first_category = list(LESSON_STRUCTURE.keys())[0]
            self.select_category(first_category)
            
    def create_category_button(self, category_id, category_data):
        """Tạo button cho danh mục"""
        btn = QPushButton()
        btn.setText(f"{category_data['name']}\n({len(category_data['lessons'])} bài)")
        btn.setObjectName("lessonButton")
        btn.setCheckable(True)
        btn.clicked.connect(lambda: self.select_category(category_id))
        
        # Thêm mô tả
        btn.setToolTip(f"Độ khó: {category_data['difficulty']}/6\n{category_data['description']}")
        
        self.category_layout.addWidget(btn)
        
    def select_category(self, category_id):
        """Chọn danh mục bài học"""
        # Bỏ chọn tất cả category buttons
        for i in range(self.category_layout.count()):
            widget = self.category_layout.itemAt(i).widget()
            if isinstance(widget, QPushButton):
                widget.setChecked(False)
                
        # Chọn category hiện tại
        for i in range(self.category_layout.count()):
            widget = self.category_layout.itemAt(i).widget()
            if isinstance(widget, QPushButton) and widget.toolTip().startswith(f"Độ khó: {LESSON_STRUCTURE[category_id]['difficulty']}"):
                widget.setChecked(True)
                break
                
        self.current_category = category_id
        category_data = get_category_by_id(category_id)
        
        # Cập nhật tiêu đề
        self.category_title.setText(f"📚 {category_data['name']}")
        
        # Hiển thị các bài học
        self.display_lessons(category_data)
        
        # Cập nhật tiến độ
        self.update_progress()
        
    def display_lessons(self, category_data):
        """Hiển thị các bài học trong danh mục"""
        # Xóa các bài học cũ
        for i in reversed(range(self.lesson_layout.count())):
            self.lesson_layout.itemAt(i).widget().setParent(None)
            
        # Tạo buttons cho từng bài học
        row = 0
        col = 0
        max_cols = 2
        
        for lesson in category_data["lessons"]:
            lesson_btn = self.create_lesson_button(lesson)
            self.lesson_layout.addWidget(lesson_btn, row, col)
            
            col += 1
            if col >= max_cols:
                col = 0
                row += 1
                
    def create_lesson_button(self, lesson):
        """Tạo button cho bài học"""
        btn = QPushButton()
        
        # Nội dung button đơn giản (không dùng HTML)
        keys_text = ', '.join(lesson['target_keys'][:3])
        if len(lesson['target_keys']) > 3:
            keys_text += '...'
        
        content = f"{lesson['name']}\n{keys_text}"
        btn.setText(content)
        btn.setObjectName("lessonButton")
        btn.setCheckable(True)
        btn.clicked.connect(lambda: self.select_lesson(lesson['id']))
        
        # Kiểm tra trạng thái hoàn thành
        if lesson['id'] in self.lesson_progress:
            progress = self.lesson_progress[lesson['id']]
            if progress.get('completed', False):
                btn.setStyleSheet(btn.styleSheet() + """
                    QPushButton {
                        background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                                   stop:0 #48bb78, stop:1 #38a169);
                        color: white;
                    }
                """)
                
        return btn
        
    def select_lesson(self, lesson_id):
        """Chọn bài học"""
        self.current_lesson = lesson_id
        self.lesson_selected.emit(lesson_id)
        
        # Cập nhật trạng thái button
        for i in range(self.lesson_layout.count()):
            widget = self.lesson_layout.itemAt(i).widget()
            if isinstance(widget, QPushButton):
                widget.setChecked(widget.toolTip() == lesson_id)
                
    def update_progress(self):
        """Cập nhật tiến độ học tập"""
        if not self.current_category:
            return
            
        category_data = get_category_by_id(self.current_category)
        total_lessons = len(category_data["lessons"])
        completed_lessons = 0
        
        for lesson in category_data["lessons"]:
            if lesson["id"] in self.lesson_progress:
                if self.lesson_progress[lesson["id"]].get("completed", False):
                    completed_lessons += 1
                    
        # Cập nhật label
        self.progress_label.setText(f"Tiến độ: {completed_lessons}/{total_lessons}")
        
        # Cập nhật progress bar
        if total_lessons > 0:
            progress_percent = int((completed_lessons / total_lessons) * 100)
            self.overall_progress.setValue(progress_percent)
        else:
            self.overall_progress.setValue(0)
            
    def mark_lesson_completed(self, lesson_id, accuracy, wpm):
        """Đánh dấu bài học đã hoàn thành"""
        self.lesson_progress[lesson_id] = {
            "completed": True,
            "accuracy": accuracy,
            "wpm": wpm,
            "timestamp": None  # Có thể thêm thời gian hoàn thành
        }
        
        # Cập nhật giao diện
        self.display_lessons(get_category_by_id(self.current_category))
        self.update_progress()
        
    def get_lesson_progress(self, lesson_id):
        """Lấy tiến độ của bài học"""
        return self.lesson_progress.get(lesson_id, {
            "completed": False,
            "accuracy": 0,
            "wpm": 0
        })
        
    def get_current_lesson(self):
        """Lấy bài học hiện tại"""
        if self.current_lesson:
            return get_lesson_by_id(self.current_lesson)
        return None
        
    def get_current_category(self):
        """Lấy danh mục hiện tại"""
        return self.current_category
