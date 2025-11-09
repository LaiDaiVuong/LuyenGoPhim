#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module menu trò chơi
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QPushButton, 
                           QLabel, QFrame, QGraphicsDropShadowEffect, QSizePolicy)
from PyQt5.QtCore import Qt, QSize, QRect
from PyQt5.QtGui import (QColor, QIcon, QPixmap, QPainter, QPainterPath,
                        QLinearGradient, QPen)

class GameButton(QPushButton):
    """Nút trò chơi tùy chỉnh với thiết kế đẹp"""
    def __init__(self, title, description, parent=None):
        super().__init__(parent)
        self.title = title
        self.description = description
        self.setup_ui()

    def setup_ui(self):
        """Thiết lập giao diện nút"""
        self.setFixedSize(300, 200)
        self.setCursor(Qt.PointingHandCursor)
        
        # Thêm hiệu ứng bóng đổ
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 50))
        shadow.setOffset(0, 5)
        self.setGraphicsEffect(shadow)

    def paintEvent(self, event):
        """Tùy chỉnh vẽ nút"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Vẽ gradient background
        gradient = QLinearGradient(0, 0, 0, self.height())
        if self.title == "Luyện gõ cổ điển":
            gradient.setColorAt(0, QColor("#4B79A1"))
            gradient.setColorAt(1, QColor("#283E51"))
        elif self.title == "Bong bóng bay":
            gradient.setColorAt(0, QColor("#FF6B6B"))
            gradient.setColorAt(1, QColor("#4ECDC4"))
        elif self.title == "Nhảy lên nào!":
            gradient.setColorAt(0, QColor("#9C27B0"))
            gradient.setColorAt(1, QColor("#673AB7"))
        else:
            gradient.setColorAt(0, QColor("#11998e"))
            gradient.setColorAt(1, QColor("#38ef7d"))

        # Vẽ nền với bo góc
        painter.setPen(Qt.NoPen)
        painter.setBrush(gradient)
        painter.drawRoundedRect(0, 0, self.width(), self.height(), 15, 15)

        # Vẽ icon
        icon_size = 64
        if self.title == "Luyện gõ cổ điển":
            self.draw_keyboard_icon(painter, int(self.width()/2 - icon_size/2), 30, icon_size)
        elif self.title == "Bong bóng bay":
            self.draw_bubble_icon(painter, int(self.width()/2 - icon_size/2), 30, icon_size)
        elif self.title == "Nhảy lên nào!":
            self.draw_jump_icon(painter, int(self.width()/2 - icon_size/2), 30, icon_size)
        else:
            self.draw_spaceship_icon(painter, int(self.width()/2 - icon_size/2), 30, icon_size)

        # Vẽ tiêu đề
        painter.setPen(Qt.white)
        font = painter.font()
        font.setPointSize(14)
        font.setBold(True)
        painter.setFont(font)
        painter.drawText(20, 120, self.width()-40, 30, 
                        Qt.AlignHCenter | Qt.TextWordWrap, self.title)

        # Vẽ mô tả
        font.setPointSize(10)
        font.setBold(False)
        painter.setFont(font)
        painter.drawText(20, 150, self.width()-40, 40, 
                        Qt.AlignHCenter | Qt.TextWordWrap, self.description)

    def draw_keyboard_icon(self, painter, x, y, size):
        """Vẽ icon bàn phím"""
        painter.save()
        painter.setPen(QPen(Qt.white, 2))
        painter.setBrush(QColor(255, 255, 255, 50))
        
        # Vẽ bàn phím
        keyboard_rect = QRect(x, y, size, int(size * 0.6))
        painter.drawRoundedRect(keyboard_rect, 5, 5)
        
        # Vẽ các phím
        key_width = int(size * 0.15)
        key_height = int(size * 0.15)
        key_spacing = int(size * 0.05)
        start_x = int(x + (size - (key_width * 4 + key_spacing * 3)) / 2)
        start_y = int(y + (size * 0.6 - (key_height * 3 + key_spacing * 2)) / 2)
        
        for row in range(3):
            for col in range(4):
                key_x = start_x + col * (key_width + key_spacing)
                key_y = start_y + row * (key_height + key_spacing)
                painter.drawRect(int(key_x), int(key_y), key_width, key_height)
        
        painter.restore()

    def draw_spaceship_icon(self, painter, x, y, size):
        """Vẽ icon phi thuyền"""
        painter.save()
        painter.setPen(QPen(Qt.white, 2))
        painter.setBrush(QColor(255, 255, 255, 50))
        
        # Vẽ thân phi thuyền
        path = QPainterPath()
        center_x = x + size/2
        path.moveTo(int(center_x), int(y))  # Đỉnh phi thuyền
        path.lineTo(int(x + size), int(y + size))  # Góc phải
        path.lineTo(int(center_x), int(y + size * 0.8))  # Điểm giữa dưới
        path.lineTo(int(x), int(y + size))  # Góc trái
        path.lineTo(int(center_x), int(y))  # Trở lại đỉnh
        
        painter.drawPath(path)
        
        # Vẽ cửa sổ phi thuyền
        window_size = int(size * 0.2)
        window_x = int(center_x - window_size/2)
        window_y = int(y + size * 0.3)
        painter.drawEllipse(window_x, window_y, window_size, window_size)
        
        painter.restore()

    def draw_bubble_icon(self, painter, x, y, size):
        """Vẽ icon bong bóng"""
        painter.save()
        painter.setPen(QPen(Qt.white, 3))
        painter.setBrush(QColor(255, 255, 255, 150))
        
        # Vẽ bóng tròn
        bubble_radius = size * 0.4
        painter.drawEllipse(int(x + size/2 - bubble_radius), int(y + size/2 - bubble_radius), 
                          int(bubble_radius * 2), int(bubble_radius * 2))
        
        # Vẽ đường cong phía dưới (như bóng bay)
        path = QPainterPath()
        path.moveTo(int(x + size/2 - bubble_radius), int(y + size/2 + bubble_radius))
        path.cubicTo(int(x + size/2 - bubble_radius/2), int(y + size/2 + bubble_radius + 10),
                    int(x + size/2 + bubble_radius/2), int(y + size/2 + bubble_radius + 10),
                    int(x + size/2 + bubble_radius), int(y + size/2 + bubble_radius))
        painter.drawPath(path)
        
        painter.restore()

    def draw_jump_icon(self, painter, x, y, size):
        """Vẽ icon nhân vật nhảy"""
        painter.save()
        painter.setPen(QPen(Qt.white, 3))
        painter.setBrush(QColor(255, 255, 255, 150))
        
        # Vẽ nhân vật nhảy (hình chữ nhật với đầu tròn)
        body_width = size * 0.4
        body_height = size * 0.5
        body_x = x + (size - body_width) / 2
        body_y = y + size * 0.3
        
        # Thân hình
        painter.drawRoundedRect(int(body_x), int(body_y), int(body_width), int(body_height), 5, 5)
        
        # Đầu
        head_size = size * 0.25
        head_x = body_x + (body_width - head_size) / 2
        head_y = body_y - head_size + 2
        painter.drawEllipse(int(head_x), int(head_y), int(head_size), int(head_size))
        
        # Vẽ đường cong nhảy lên
        path = QPainterPath()
        path.moveTo(int(x), int(y + size))
        path.cubicTo(int(x + size/3), int(y + size * 0.7),
                    int(x + size * 2/3), int(y + size * 0.5),
                    int(x + size), int(y + size * 0.3))
        painter.drawPath(path)
        
        painter.restore()

    def enterEvent(self, event):
        """Hiệu ứng khi di chuột vào"""
        shadow = self.graphicsEffect()
        shadow.setBlurRadius(30)
        shadow.setOffset(0, 8)

    def leaveEvent(self, event):
        """Hiệu ứng khi di chuột ra"""
        shadow = self.graphicsEffect()
        shadow.setBlurRadius(20)
        shadow.setOffset(0, 5)

class GameMenu(QWidget):
    """Widget menu trò chơi"""
    def __init__(self, main_window):
        super().__init__()
        self.main_window = main_window
        self.setup_ui()

    def setup_ui(self):
        """Thiết lập giao diện"""
        layout = QVBoxLayout(self)
        layout.setSpacing(30)
        layout.setContentsMargins(50, 50, 50, 50)
        
        # Tiêu đề
        title = QLabel("Trò chơi luyện gõ phím")
        title.setObjectName("pageTitle")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Dòng mô tả
        desc = QLabel("Chọn một trò chơi để bắt đầu luyện tập")
        desc.setObjectName("pageDescription")
        desc.setAlignment(Qt.AlignCenter)
        layout.addWidget(desc)
        
        # Khung chứa các nút trò chơi
        games_frame = QFrame()
        games_frame.setObjectName("gamesContainer")
        games_layout = QHBoxLayout(games_frame)
        games_layout.setSpacing(40)
        games_layout.setContentsMargins(0, 30, 0, 30)
        games_layout.setAlignment(Qt.AlignCenter)
        
        # Nút trò chơi gõ phím cổ điển
        classic_game = GameButton(
            "Luyện gõ cổ điển",
            "Nhiều chế độ: Cơ bản, Thử thách tốc độ, Đua thời gian và Sinh tồn"
        )
        classic_game.clicked.connect(lambda: self.main_window.show_game_page("typing_game"))
        games_layout.addWidget(classic_game)
        
        # Nút trò chơi bắn máy bay
        space_game = GameButton(
            "Bắn máy bay",
            "Tiêu diệt phi thuyền địch bằng cách gõ từ chính xác"
        )
        space_game.clicked.connect(lambda: self.main_window.show_game_page("space_game"))
        games_layout.addWidget(space_game)
        
        # Nút trò chơi bong bóng
        bubble_game = GameButton(
            "Bong bóng bay",
            "Bắn vỡ bong bóng chứa từ tiếng Việt bằng cách gõ đúng từ"
        )
        bubble_game.clicked.connect(lambda: self.main_window.show_game_page("bubble_game"))
        games_layout.addWidget(bubble_game)
        
        # Nút trò chơi nhảy lên
        jump_game = GameButton(
            "Nhảy lên nào!",
            "Nhảy lên các thanh ngang bằng cách gõ đúng từ tiếng Việt"
        )
        jump_game.clicked.connect(lambda: self.main_window.show_game_page("jump_game"))
        games_layout.addWidget(jump_game)
        
        layout.addWidget(games_frame)
        layout.addStretch()
        
        # Thiết lập style
        self.setStyleSheet("""
            #pageTitle {
                font-size: 36px;
                font-weight: bold;
                color: #2c3e50;
                margin-bottom: 10px;
            }
            
            #pageDescription {
                font-size: 18px;
                color: #7f8c8d;
                margin-bottom: 20px;
            }
            
            #gamesContainer {
                background: transparent;
            }
        """)