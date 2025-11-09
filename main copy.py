#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Phần mềm luyện gõ phím chuyên nghiệp
Tác giả: AI Assistant
Phiên bản: 1.0.0
"""

import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QStackedWidget,
                             QFrame, QGridLayout, QMessageBox)
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QFont, QPixmap, QIcon, QPalette, QColor

# Import các module của ứng dụng
from typing_practice import TypingPractice
from speed_typing import SpeedTyping
from typing_game import TypingGame
from space_typing_game import SpaceTypingGame
from game_menu import GameMenu
from lesson_manager import LessonManager
from styles import get_main_style, get_button_style, get_title_style


class MainWindow(QMainWindow):
    """Cửa sổ chính của ứng dụng luyện gõ phím"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Phần mềm luyện gõ phím chuyên nghiệp")
        self.setMinimumSize(1000, 700)
        
        # Thiết lập icon cho ứng dụng
        self.setWindowIcon(QIcon("icon.ico"))
        
        # Khởi tạo các module trước
        self.lesson_manager = LessonManager()
        self.typing_practice = TypingPractice()
        self.speed_typing = SpeedTyping()
        self.typing_game = TypingGame()
        self.space_typing_game = SpaceTypingGame()
        self.game_menu = GameMenu(self)  # Thêm menu game mới với main window
        
        # Thiết lập giao diện
        self.setup_ui()
        self.setup_styles()
        
        # Kết nối signals
        self.connect_signals()
        
        # Thiết lập toàn màn hình sau khi khởi tạo xong
        self.setup_fullscreen()
    
    def setup_fullscreen(self):
        """Thiết lập cửa sổ toàn màn hình"""
        # Lấy kích thước màn hình
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()
        
        # Thiết lập cửa sổ để chiếm toàn bộ màn hình
        self.setGeometry(0, 0, screen_geometry.width(), screen_geometry.height())
        self.setWindowState(Qt.WindowMaximized)
        self.showMaximized()
        
    def setup_ui(self):
        """Thiết lập giao diện người dùng"""
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout chính
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(8, 8, 8, 8)  # Giảm từ 10 xuống 8
        main_layout.setSpacing(8)  # Giảm từ 10 xuống 8
        
        # Sidebar menu
        self.create_sidebar(main_layout)
        
        # Khu vực nội dung chính
        self.create_content_area(main_layout)
        
    def create_sidebar(self, parent_layout):
        """Tạo sidebar menu"""
        self.sidebar = QFrame()
        self.sidebar.setFixedWidth(220)  # Giảm từ 280 xuống 220
        self.sidebar.setObjectName("sidebar")
        
        sidebar_layout = QVBoxLayout(self.sidebar)
        sidebar_layout.setContentsMargins(8, 8, 8, 8)  # Giảm từ 10 xuống 8
        sidebar_layout.setSpacing(8)  # Giảm từ 10 xuống 8
        
        # Logo/Tiêu đề
        self.title_label = QLabel("⌨️ Luyện Gõ Phím")
        self.title_label.setObjectName("title")
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setContentsMargins(0, 0, 0, 6)  # Giảm từ 10 xuống 6
        sidebar_layout.addWidget(self.title_label)
        
        # Menu buttons container
        self.menu_container = QWidget()
        self.menu_layout = QVBoxLayout(self.menu_container)
        self.menu_layout.setContentsMargins(0, 0, 0, 0)
        self.menu_layout.setSpacing(8)  # Tăng khoảng cách giữa các nút
        
        # Menu buttons
        self.menu_buttons = {}
        
        menu_items = [
            ("🏠", "Trang chủ", "home"),
            ("📚", "Luyện gõ phím", "practice"),
            ("⚡", "Luyện gõ nhanh", "speed"),
            ("🎮", "Trò chơi", "games"),
            ("❓", "Hướng dẫn", "help")
        ]
        
        for icon, text, key in menu_items:
            btn = QPushButton(f"{icon} {text}")
            btn.setObjectName("menuButton")
            btn.setCheckable(True)
            if key == "games":
                btn.clicked.connect(lambda: self.show_game_page("games"))
            else:
                btn.clicked.connect(lambda checked, k=key: self.switch_page(k))
            btn.setFixedHeight(40)
            self.menu_buttons[key] = btn
            self.menu_layout.addWidget(btn)
            
        sidebar_layout.addWidget(self.menu_container)
        
        # Đặt trang chủ làm mặc định
        self.menu_buttons["home"].setChecked(True)
        
        sidebar_layout.addStretch()
        
        # Thông tin phiên bản
        version_label = QLabel("Phiên bản 1.0.0")
        version_label.setObjectName("version")
        version_label.setAlignment(Qt.AlignCenter)
        sidebar_layout.addWidget(version_label)
        
        parent_layout.addWidget(self.sidebar)
        
    def create_content_area(self, parent_layout):
        """Tạo khu vực nội dung chính"""
        content_frame = QFrame()
        content_frame.setObjectName("contentArea")
        
        content_layout = QVBoxLayout(content_frame)
        content_layout.setContentsMargins(15, 15, 15, 15)
        
        # Stacked widget để chuyển đổi giữa các trang
        self.stacked_widget = QStackedWidget()
        content_layout.addWidget(self.stacked_widget)
        
        # Tạo các trang
        self.create_home_page()
        self.create_practice_page()
        self.create_speed_page()
        self.create_game_page()
        self.create_help_page()
        
        parent_layout.addWidget(content_frame)
        
    def create_home_page(self):
        """Tạo trang chủ"""
        home_widget = QWidget()
        layout = QVBoxLayout(home_widget)
        layout.setAlignment(Qt.AlignCenter)
        
        # Tiêu đề chào mừng
        welcome_label = QLabel("Chào mừng đến với phần mềm luyện gõ phím!")
        welcome_label.setObjectName("welcomeTitle")
        welcome_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(welcome_label)
        
        # Mô tả
        desc_label = QLabel(
            "Phần mềm luyện gõ phím chuyên nghiệp với các tính năng:\n"
            "• Luyện gõ 10 ngón với các bài học từ cơ bản đến nâng cao\n"
            "• Luyện gõ nhanh với văn bản tiếng Việt\n"
            "• Trò chơi gõ phím thú vị và hấp dẫn"
        )
        desc_label.setObjectName("description")
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setWordWrap(True)
        layout.addWidget(desc_label)
        
        # Quick start buttons
        quick_layout = QHBoxLayout()
        quick_layout.setSpacing(20)
        
        # Định nghĩa các nút và hành động tương ứng
        quick_buttons = [
            ("🚀 Bắt đầu luyện tập", lambda: self.switch_page("practice")),
            ("⚡ Luyện gõ nhanh", lambda: self.switch_page("speed")),
            ("🎮 Chơi game", lambda: self.show_game_page("games"))
        ]
        
        for text, action in quick_buttons:
            btn = QPushButton(text)
            btn.setObjectName("quickButton")
            btn.clicked.connect(action)
            quick_layout.addWidget(btn)
        
        layout.addLayout(quick_layout)
        layout.addStretch()
        
        self.stacked_widget.addWidget(home_widget)
        
    def create_practice_page(self):
        """Tạo trang luyện gõ 10 ngón"""
        self.stacked_widget.addWidget(self.typing_practice)
        
    def create_speed_page(self):
        """Tạo trang luyện gõ nhanh"""
        self.stacked_widget.addWidget(self.speed_typing)
        
    def create_game_page(self):
        """Tạo trang trò chơi"""
        # Tạo một widget chứa để chứa tất cả các game
        self.game_container = QWidget()
        self.game_stack = QStackedWidget()
        layout = QVBoxLayout(self.game_container)
        layout.addWidget(self.game_stack)
        
        # Thêm các widget game vào game_stack
        self.game_stack.addWidget(self.game_menu)  # Index 0
        self.game_stack.addWidget(self.typing_game)  # Index 1
        self.game_stack.addWidget(self.space_typing_game)  # Index 2
        
        # Thêm game_container vào stacked_widget chính
        self.stacked_widget.addWidget(self.game_container)
        
    def create_help_page(self):
        """Tạo trang hướng dẫn"""
        help_widget = QWidget()
        layout = QVBoxLayout(help_widget)
        
        title = QLabel("❓ Hướng dẫn sử dụng")
        title.setObjectName("pageTitle")
        layout.addWidget(title)
        
        help_text = QLabel("""
        <h3>Hướng dẫn sử dụng phần mềm luyện gõ phím:</h3>
        
        <h4>1. Luyện gõ 10 ngón:</h4>
        <p>• Chọn bài học phù hợp với trình độ của bạn</p>
        <p>• Bắt đầu từ hàng phím cơ sở, sau đó chuyển sang các hàng khác</p>
        <p>• Gõ chính xác các ký tự được hiển thị</p>
        <p>• Ký tự đang gõ sẽ được đánh dấu màu xanh</p>
        <p>• Ký tự gõ sai sẽ được tô màu đỏ</p>
        
        <h4>2. Luyện gõ nhanh:</h4>
        <p>• Gõ nhanh và chính xác văn bản được hiển thị</p>
        <p>• Theo dõi tốc độ gõ (WPM) và độ chính xác</p>
        <p>• Cố gắng cải thiện kỷ lục của bạn</p>
        
        <h4>3. Trò chơi gõ phím:</h4>
        <p>• Tham gia các trò chơi thú vị để luyện gõ</p>
        <p>• Vừa học vừa chơi, tăng hứng thú luyện tập</p>
        
        <h4>Mẹo luyện tập:</h4>
        <p>• Luyện tập đều đặn mỗi ngày</p>
        <p>• Không nhìn xuống bàn phím khi gõ</p>
        <p>• Giữ tư thế ngồi đúng</p>
        <p>• Bắt đầu chậm, sau đó tăng tốc độ dần</p>
        """)
        help_text.setWordWrap(True)
        help_text.setObjectName("helpText")
        layout.addWidget(help_text)
        
        self.stacked_widget.addWidget(help_widget)
        
    def setup_styles(self):
        """Thiết lập CSS cho giao diện"""
        self.setStyleSheet(get_main_style())
        
    def connect_signals(self):
        """Kết nối các signal"""
        # Kết nối signals từ các module con nếu cần
        pass
        

    def show_game_page(self, game_type):
        """Hiển thị trang trò chơi được chọn"""
        # Xử lý nút menu
        self.menu_buttons["games"].setChecked(True)
        
        # Chuyển đến trang trò chơi
        self.stacked_widget.setCurrentWidget(self.game_container)
        
        # Chuyển đến trò chơi tương ứng trong game_stack
        if game_type == "typing_game":
            self.game_stack.setCurrentWidget(self.typing_game)
        elif game_type == "space_game":
            # Khi chuyển sang space game, thiết lập fullscreen nếu cần
            if not self.space_typing_game.isVisible():
                self.space_typing_game.setup_fullscreen()
            self.game_stack.setCurrentWidget(self.space_typing_game)
        else:  # Mặc định hiện menu game
            self.game_stack.setCurrentWidget(self.game_menu)
            
    def switch_page(self, page_key):
        """Chuyển đổi giữa các trang"""
        # Bỏ chọn tất cả buttons
        for btn in self.menu_buttons.values():
            if btn != self.menu_buttons.get("games"):
                btn.setChecked(False)
            
        # Chọn button hiện tại
        if page_key in self.menu_buttons and page_key != "games":
            self.menu_buttons[page_key].setChecked(True)
            
        # Chuyển trang
        page_map = {
            "home": 0,
            "practice": 1,
            "speed": 2,
            "games": 3,
            "help": 4
        }
        
        if page_key in page_map:
            self.stacked_widget.setCurrentIndex(page_map[page_key])
            
    def closeEvent(self, event):
        """Xử lý khi đóng ứng dụng"""
        # Tạo MessageBox với icon custom
        msg = QMessageBox()
        msg.setWindowTitle("Xác nhận thoát")
        msg.setWindowIcon(QIcon("icon.ico"))
        msg.setText("Bạn có chắc chắn muốn thoát ứng dụng?")
        msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No)
        msg.setDefaultButton(QMessageBox.No)
        
        reply = msg.exec_()
        
        if reply == QMessageBox.Yes:
            event.accept()
        else:
            event.ignore()


def main():
    """Hàm main để chạy ứng dụng"""
    app = QApplication(sys.argv)
    app.setApplicationName("Phần mềm luyện gõ phím")
    app.setApplicationVersion("1.0.0")
    
    # Thiết lập font mặc định
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    # Tạo và hiển thị cửa sổ chính
    window = MainWindow()
    window.show()
    
    # Chạy ứng dụng
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
