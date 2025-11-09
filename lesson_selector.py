#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Widget chọn bài học với danh sách dạng cây (danh mục -> bài học)
"""

from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QFrame, 
    QProgressBar, QSizePolicy, QTreeWidget, QTreeWidgetItem
)
from PyQt5.QtCore import Qt, pyqtSignal

from data.lessons import LESSON_STRUCTURE, get_lesson_by_id, get_category_by_id


class LessonSelector(QWidget):
    """Widget chọn bài học dạng cây"""

    lesson_selected = pyqtSignal(str)  # Signal khi chọn bài học
    category_changed = pyqtSignal(str)  # Signal khi thay đổi danh mục

    def __init__(self):
        super().__init__()
        self.current_category = None
        self.current_lesson = None
        self.lesson_progress = {}  # Lưu tiến độ của từng bài học

        # Dành cho TreeWidget
        self.category_items = {}  # category_id -> QTreeWidgetItem
        self.lesson_items = {}    # lesson_id -> QTreeWidgetItem

        self.setup_ui()
        self.build_tree()
        
        # Tự động load bài đầu tiên
        first_lesson = self.get_first_lesson_id()
        if first_lesson:
            self.select_lesson(first_lesson)

    def setup_ui(self):
        """Thiết lập giao diện"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(8)

        # Create container for tree view
        container = QFrame()
        container.setObjectName("combinedList")
        container.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Expanding)
        container.setMaximumWidth(280)  # Giới hạn chiều rộng tối đa
        container.setMinimumWidth(220)  # Đặt chiều rộng tối thiểu
        
        vbox = QVBoxLayout(container)
        vbox.setContentsMargins(6, 6, 6, 6)  # Giảm margins
        vbox.setSpacing(4)  # Giảm spacing
        
        # Add title
        title_label = QLabel("📚 Danh sách bài học")
        title_label.setObjectName("lessonLabel")
        vbox.addWidget(title_label)
        
        # Create and configure tree widget
        self.tree = QTreeWidget()
        self.tree.setObjectName("lessonTree") 
        self.tree.setHeaderHidden(True)
        self.tree.itemClicked.connect(self.on_tree_item_clicked)
        self.tree.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        vbox.addWidget(self.tree)
        
        # Add progress info
        self.progress_info = QLabel("Tiến độ: 0/0")
        self.progress_info.setObjectName("progressInfo")
        self.progress_info.setAlignment(Qt.AlignCenter)
        vbox.addWidget(self.progress_info)
        
        # Configure stretch factors
        vbox.setStretch(0, 0)  # title
        vbox.setStretch(1, 1)  # tree
        vbox.setStretch(2, 0)  # progress info
        
        # Add container to main layout
        layout.addWidget(container)

        layout.addWidget(container)

        # Progress bar
        self.create_progress_section(layout)

    def get_first_lesson_id(self):
        """Lấy ID của bài học đầu tiên"""
        if LESSON_STRUCTURE:
            first_category = list(LESSON_STRUCTURE.values())[0]
            if first_category and first_category['lessons']:
                return first_category['lessons'][0]['id']
        return None
        
    def select_lesson(self, lesson_id):
        """Chọn một bài học cụ thể và emit signal"""
        if lesson_id in self.lesson_items:
            item = self.lesson_items[lesson_id]
            self.tree.setCurrentItem(item)
            self.lesson_selected.emit(lesson_id)

    def create_progress_section(self, parent_layout):
        """Tạo phần progress bar"""
        progress_frame = QFrame()
        progress_frame.setObjectName("progressFrame")

        progress_layout = QVBoxLayout(progress_frame)
        progress_layout.setContentsMargins(8, 8, 8, 8)
        progress_layout.setSpacing(5)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setObjectName("lessonProgressBar")
        self.progress_bar.setValue(0)
        progress_layout.addWidget(self.progress_bar)

        parent_layout.addWidget(progress_frame)

    def build_tree(self):
        """Xây dựng danh sách dạng cây từ LESSON_STRUCTURE"""
        self.tree.clear()
        self.category_items.clear()
        self.lesson_items.clear()

        # Danh sách thứ tự cố định các danh mục
        ordered_categories = ["basic_row", "upper_row", "lower_row", "numbers", "vietnamese_no_tone", "vietnamese_with_tones"]
        
        # Thêm các danh mục theo thứ tự đã định
        for category_id in ordered_categories:
            if category_id in LESSON_STRUCTURE:
                category_data = LESSON_STRUCTURE[category_id]
                category_text = f"📁 {category_data['name']} ({len(category_data['lessons'])} bài)"
            cat_item = QTreeWidgetItem([category_text])
            cat_item.setData(0, Qt.UserRole, {"type": "category", "id": category_id})
            self.tree.addTopLevelItem(cat_item)
            self.category_items[category_id] = cat_item

            for lesson in category_data["lessons"]:
                status = ""
                if lesson["id"] in self.lesson_progress and self.lesson_progress[lesson["id"]].get("completed", False):
                    status = " ✅"
                child = QTreeWidgetItem([f"📖 {lesson['name']}{status}"])
                child.setData(0, Qt.UserRole, {"type": "lesson", "id": lesson["id"], "category_id": category_id})
                cat_item.addChild(child)
                self.lesson_items[lesson["id"]] = child

        # Tự động mở danh mục đầu tiên và chọn bài đầu tiên
        if self.tree.topLevelItemCount() > 0:
            first_cat = self.tree.topLevelItem(0)
            first_cat.setExpanded(True)
            if first_cat.childCount() > 0:
                first_lesson_item = first_cat.child(0)
                self.tree.setCurrentItem(first_lesson_item)
                data = first_lesson_item.data(0, Qt.UserRole)
                if data and data.get("type") == "lesson":
                    # Tự động phát signal để vào bài đầu tiên
                    self.lesson_selected.emit(data.get("id"))
                    self.on_tree_item_clicked(first_lesson_item)

    def on_tree_item_clicked(self, item, column=0):
        """Xử lý khi click vào item trong tree"""
        if not item:
            return
            
        data = item.data(0, Qt.UserRole)
        if not data:
            return
            
        if data.get("type") == "lesson":
            lesson_id = data.get("id")
            category_id = data.get("category_id")
            if lesson_id and category_id:
                self.current_category = category_id
                self.current_lesson = lesson_id
                self.lesson_selected.emit(lesson_id)
                self.on_lesson_button_clicked(lesson_id)

    def on_lesson_button_clicked(self, lesson_id):
        """Xử lý khi chọn bài học"""
        self.current_lesson = lesson_id

        # Tìm danh mục chứa bài học này
        for category_id, category_data in LESSON_STRUCTURE.items():
            for lesson in category_data["lessons"]:
                if lesson["id"] == lesson_id:
                    self.current_category = category_id
                    break

        # Chọn item tương ứng trong tree và mở rộng danh mục
        if lesson_id in self.lesson_items:
            lesson_item = self.lesson_items[lesson_id]
            self.tree.setCurrentItem(lesson_item)
            parent = lesson_item.parent()
            if parent:
                parent.setExpanded(True)

    def start_lesson(self):
        """Bắt đầu bài học"""
        if self.current_lesson:
            self.lesson_selected.emit(self.current_lesson)

    def update_progress(self):
        """Cập nhật tiến độ học tập"""
        if not self.current_category:
            return

        category_data = get_category_by_id(self.current_category)
        if not category_data:
            return

        total_lessons = len(category_data["lessons"])
        completed_lessons = 0

        for lesson in category_data["lessons"]:
            if lesson["id"] in self.lesson_progress:
                if self.lesson_progress[lesson["id"]].get("completed", False):
                    completed_lessons += 1

        # Cập nhật label
        self.progress_info.setText(f"Tiến độ: {completed_lessons}/{total_lessons}")

        # Cập nhật progress bar
        if total_lessons > 0:
            progress_percent = int((completed_lessons / total_lessons) * 100)
            self.progress_bar.setValue(progress_percent)
        else:
            self.progress_bar.setValue(0)

    def mark_lesson_completed(self, lesson_id, accuracy, wpm):
        """Đánh dấu bài học đã hoàn thành"""
        self.lesson_progress[lesson_id] = {
            "completed": True,
            "accuracy": accuracy,
            "wpm": wpm,
            "timestamp": None
        }

        # Đánh dấu hoàn thành trên Tree item nếu có
        if lesson_id in self.lesson_items:
            node = self.lesson_items[lesson_id]
            text = node.text(0)
            if " ✅" not in text:
                node.setText(0, text + " ✅")

        # Cập nhật progress
        self.update_progress()

    def advance_to_next_category(self):
        """Chuyển sang danh mục tiếp theo"""
        # Danh sách thứ tự cố định các danh mục (sửa "number_row" thành "numbers" và thêm "vietnamese_with_tones")
        ordered_categories = ["basic_row", "upper_row", "lower_row", "numbers", "vietnamese_no_tone", "vietnamese_with_tones"]
        
        if self.current_category in ordered_categories:
            current_index = ordered_categories.index(self.current_category)
            if current_index < len(ordered_categories) - 1:
                next_category_id = ordered_categories[current_index + 1]
                if next_category_id in LESSON_STRUCTURE:  # Kiểm tra xem danh mục có tồn tại không
                    # Mở rộng trên tree và chọn bài đầu tiên
                    if next_category_id in self.category_items:
                        cat_item = self.category_items[next_category_id]
                        cat_item.setExpanded(True)
                        # Cập nhật current_category nhưng không tự động chọn bài
                        self.current_category = next_category_id
                        return True
        return False

    def get_next_lesson(self):
        """Lấy bài học tiếp theo"""
        if not self.current_category or not self.current_lesson:
            return None

        category_data = get_category_by_id(self.current_category)
        if not category_data:
            return None

        # Tìm vị trí bài học hiện tại trong danh mục
        current_index = -1
        for i, lesson in enumerate(category_data["lessons"]):
            if lesson["id"] == self.current_lesson:
                current_index = i
                break

        # Kiểm tra xem còn bài nào trong danh mục hiện tại không
        if current_index >= 0 and current_index < len(category_data["lessons"]) - 1:
            next_lesson = category_data["lessons"][current_index + 1]
            return next_lesson["id"]
        
        # Nếu là bài cuối cùng của danh mục hiện tại, chuyển sang danh mục mới
        if self.advance_to_next_category():
            # Lấy danh mục mới
            new_category_data = get_category_by_id(self.current_category)
            if new_category_data and new_category_data["lessons"]:
                # Trả về ID của bài đầu tiên trong danh mục mới
                return new_category_data["lessons"][0]["id"]

        return None

    def get_current_lesson(self):
        """Lấy bài học hiện tại"""
        if self.current_lesson:
            return get_lesson_by_id(self.current_lesson)
        return None

    def get_current_category(self):
        """Lấy danh mục hiện tại"""
        return self.current_category


