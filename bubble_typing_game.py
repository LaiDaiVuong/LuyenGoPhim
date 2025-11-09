#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module trò chơi bong bóng bay bằng gõ phím
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QHBoxLayout,
                           QPushButton, QApplication, QFrame, QDialog, QButtonGroup,
                           QRadioButton, QDialogButtonBox, QGridLayout, QSpacerItem, QSizePolicy)
from PyQt5.QtCore import Qt, QTimer, QRectF, QPointF, QPropertyAnimation, QEasingCurve, QTime
from PyQt5.QtGui import (QPainter, QPen, QColor, QBrush, QFont, QRadialGradient, QLinearGradient, QPixmap, QIcon)
import random
import math
import os
import importlib.util

class Bubble:
    """Lớp đại diện cho một quả bóng"""
    def __init__(self, word, x, y, speed=1, is_boss=False):
        self.word = word
        self.x = x
        self.y = y
        self.speed = speed
        self.radius = 200 if is_boss else 50  # Boss lớn hơn nhiều (200px), bóng thường 50px
        self.color = QColor(random.randint(100, 255), random.randint(100, 255), random.randint(100, 255), 180)
        self.popped = False
        self.typed_chars = 0  # Số ký tự đã gõ đúng
        
        # Hiệu ứng rung
        self.shake_timer = 0  # Thời gian rung còn lại (frames)
        self.shake_intensity = 0  # Cường độ rung
        self.original_x = x  # Vị trí gốc
        self.original_y = y
        
        self.is_boss = is_boss  # Đánh dấu là boss

    def move(self):
        """Di chuyển bóng lên trên"""
        # Lưu vị trí trước khi di chuyển
        old_x = self.x
        old_y = self.y
        
        self.y -= self.speed
        
        # Cập nhật vị trí gốc nếu không đang rung
        if self.shake_timer == 0:
            self.original_x = self.x
            self.original_y = self.y
        
        # Cập nhật hiệu ứng rung
        if self.shake_timer > 0:
            self.shake_timer -= 1
            # Tạo offset ngẫu nhiên cho hiệu ứng rung
            shake_offset_x = random.uniform(-self.shake_intensity, self.shake_intensity)
            shake_offset_y = random.uniform(-self.shake_intensity, self.shake_intensity)
            self.x = self.original_x + shake_offset_x
            self.y = self.original_y + shake_offset_y

    def shake(self, duration=10, intensity=3):
        """Kích hoạt hiệu ứng rung"""
        self.shake_timer = duration  # Thời gian rung (frames)
        self.shake_intensity = intensity  # Cường độ rung (pixels)
        self.original_x = self.x  # Lưu vị trí hiện tại làm gốc
        self.original_y = self.y

    def contains_point(self, px, py):
        """Kiểm tra điểm có nằm trong bóng không"""
        return (px - self.x)**2 + (py - self.y)**2 <= self.radius**2

    def draw(self, painter, current_word=""):
        """Vẽ bóng"""
        if self.popped:
            return

        # Gradient cho bóng
        gradient = QRadialGradient(self.x, self.y, self.radius)
        gradient.setColorAt(0, self.color)
        gradient.setColorAt(1, QColor(self.color.red(), self.color.green(), self.color.blue(), 100))

        painter.setBrush(QBrush(gradient))
        painter.setPen(QPen(Qt.white, 2))
        painter.drawEllipse(int(self.x - self.radius), int(self.y - self.radius),
                          int(self.radius * 2), int(self.radius * 2))

        # Vẽ từ với tô màu phần đã gõ đúng
        self.draw_word_with_highlight(painter)

    def draw_word_with_highlight(self, painter):
        """Vẽ từ với phần đã gõ được tô màu xanh trên cùng 1 hàng"""
        # Font lớn hơn cho văn bản trong bóng
        font = QFont("Arial", 16, QFont.Bold)
        painter.setFont(font)

        # Tính tổng width của toàn bộ text để căn giữa
        total_width = painter.fontMetrics().width(self.word)
        
        # Tính vị trí bắt đầu để căn giữa
        x_start = self.x - total_width / 2
        y_center = self.y
        
        for i, char in enumerate(self.word):
            if i < self.typed_chars:
                # Ký tự đã gõ đúng: màu xanh lá
                painter.setPen(QColor(0, 150, 0))
            else:
                # Ký tự chưa gõ: màu đen
                painter.setPen(Qt.black)
            
            # Xử lý khoảng trắng đã gõ: vẽ cột màu thay vì text
            if i < self.typed_chars and char == ' ':
                # Vẽ cột màu xanh lá cho khoảng trắng đã gõ
                bar_width = 6  # Chiều rộng cột
                bar_height = 3  # Chiều cao cột
                bar_x = x_start + 2  # Căn giữa một chút
                bar_y = y_center - bar_height // 2
                painter.fillRect(int(bar_x), int(bar_y), bar_width, bar_height, QColor(0, 150, 0))
                x_start += bar_width + 4  # Khoảng cách giữa các ký tự
            else:
                # Vẽ ký tự bình thường
                char_to_draw = char
                char_width = painter.fontMetrics().width(char_to_draw)
                painter.drawText(int(x_start), int(y_center - 15), char_width, 30, Qt.AlignLeft, char_to_draw)
                x_start += char_width


class Explosion:
    """Lớp đại diện cho hiệu ứng nổ"""
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.particles = []
        self.lifetime = 30  # 30 frames
        self.create_particles()

    def create_particles(self):
        """Tạo các hạt cho hiệu ứng nổ"""
        for _ in range(8):  # 8 hạt
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(2, 6)
            size = random.uniform(3, 8)
            color = QColor(random.randint(200, 255), random.randint(100, 200), random.randint(0, 100))
            self.particles.append({
                'x': self.x,
                'y': self.y,
                'vx': math.cos(angle) * speed,
                'vy': math.sin(angle) * speed,
                'size': size,
                'color': color,
                'life': self.lifetime
            })

    def update(self):
        """Cập nhật hiệu ứng nổ"""
        self.lifetime -= 1
        for particle in self.particles:
            particle['x'] += particle['vx']
            particle['y'] += particle['vy']
            particle['life'] -= 1

    def draw(self, painter):
        """Vẽ hiệu ứng nổ"""
        for particle in self.particles:
            if particle['life'] > 0:
                alpha = int(255 * (particle['life'] / 30))  # Fade out
                color = QColor(particle['color'])
                color.setAlpha(alpha)
                painter.setPen(Qt.NoPen)
                painter.setBrush(QBrush(color))
                painter.drawEllipse(int(particle['x'] - particle['size']/2),
                                  int(particle['y'] - particle['size']/2),
                                  int(particle['size']), int(particle['size']))

    def is_finished(self):
        """Kiểm tra hiệu ứng đã kết thúc"""
        return self.lifetime <= 0

class BubbleTypingGame(QWidget):
    """Lớp trò chơi bong bóng bay bằng gõ phím"""
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        """Khởi tạo giao diện"""
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.setLayout(layout)

        # Tạo widget cho trò chơi
        self.game_widget = BubbleGameWidget(self)
        layout.addWidget(self.game_widget)

        # Thiết lập cửa sổ
        self.setWindowTitle('Trò chơi bong bóng')
        try:
            from PyQt5.QtGui import QIcon
            self.setWindowIcon(QIcon("icon.ico"))
        except:
            pass

class GameOverDialog(QDialog):
    """Dialog game over tùy chỉnh với giao diện đẹp"""

    def __init__(self, reason, score, parent=None):
        super().__init__(parent)
        self.reason = reason
        self.score = score
        self.init_ui()

        # Cài đặt dialog
        self.setWindowTitle("🎮 Game Over")
        self.setModal(True)
        self.setFixedSize(450, 300)
        self.setWindowFlags(self.windowFlags() & ~Qt.WindowContextHelpButtonHint)

        # Animation fade in
        self.fade_in()

    def init_ui(self):
        """Khởi tạo giao diện"""
        # Layout chính
        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(20)

        # Icon và tiêu đề
        header_layout = QHBoxLayout()

        # Icon game over
        icon_label = QLabel("💥")
        icon_label.setFont(QFont("Arial", 48))
        icon_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(icon_label)

        # Tiêu đề
        title_label = QLabel("GAME OVER")
        title_label.setFont(QFont("Arial", 28, QFont.Bold))
        title_label.setStyleSheet("color: #e74c3c;")  # Màu đỏ
        title_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(title_label)

        layout.addLayout(header_layout)

        # Thông tin game over
        info_label = QLabel(f"{self.reason}")
        info_label.setFont(QFont("Arial", 16))
        info_label.setStyleSheet("color: #2c3e50;")
        info_label.setAlignment(Qt.AlignCenter)
        info_label.setWordWrap(True)
        layout.addWidget(info_label)

        # Điểm số
        score_label = QLabel(f"🏆 Điểm cuối cùng: {self.score}")
        score_label.setFont(QFont("Arial", 20, QFont.Bold))
        score_label.setStyleSheet("color: #f39c12;")  # Màu cam
        score_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(score_label)

        # Spacer
        layout.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # Nút OK
        ok_button = QPushButton("🎯 Chơi lại")
        ok_button.setFont(QFont("Arial", 16, QFont.Bold))
        ok_button.setFixedSize(200, 50)
        ok_button.setStyleSheet("""
            QPushButton {
                background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #3498db, stop:1 #2980b9);
                color: white;
                border: 2px solid #21618c;
                border-radius: 10px;
            }
            QPushButton:hover {
                background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #5dade2, stop:1 #3498db);
            }
            QPushButton:pressed {
                background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #21618c, stop:1 #1b4f72);
            }
        """)
        ok_button.clicked.connect(self.accept)
        layout.addWidget(ok_button, alignment=Qt.AlignCenter)

    def paintEvent(self, event):
        """Vẽ background gradient"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Gradient background
        gradient = QLinearGradient(0, 0, 0, self.height())
        gradient.setColorAt(0, QColor("#ffeaa7"))  # Màu vàng nhạt
        gradient.setColorAt(0.5, QColor("#fab1a0"))  # Màu cam nhạt
        gradient.setColorAt(1, QColor("#fd79a8"))  # Màu hồng

        painter.fillRect(self.rect(), QBrush(gradient))

        # Vẽ border
        painter.setPen(QPen(QColor("#e17055"), 3))
        painter.setBrush(Qt.NoBrush)
        painter.drawRoundedRect(5, 5, self.width()-10, self.height()-10, 15, 15)

    def fade_in(self):
        """Animation fade in"""
        self.setWindowOpacity(0.0)

        # Animation cho opacity
        self.animation = QPropertyAnimation(self, b"windowOpacity")
        self.animation.setDuration(500)  # 500ms
        self.animation.setStartValue(0.0)
        self.animation.setEndValue(1.0)
        self.animation.setEasingCurve(QEasingCurve.InOutQuad)
        self.animation.start()

class BubbleGameWidget(QWidget):
    """Widget chính của trò chơi bong bóng"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFocusPolicy(Qt.StrongFocus)

        # Flag để đảm bảo dialog chỉ hiển thị một lần
        self.difficulty_selected = False

        # Thiết lập background - bỏ setStyleSheet vì không hỗ trợ gradient phức tạp
        # Sẽ vẽ background trong paintEvent

        # Khởi tạo wave system
        self.current_wave = 1
        self.bubbles_in_wave = 0
        self.boss_active = False
        self.wave_complete = False
        self.total_bubbles_destroyed = 0  # Đếm tổng số bubble đã tiêu diệt
        self.total_bubbles_spawned = 0  # Đếm tổng số bubble đã spawn
        self.waiting_for_boss = False  # Flag để dừng spawn khi chờ boss

        # Khởi tạo game với độ khó mặc định
        self.difficulty = "medium"  # Mặc định
        self.setup_difficulty_settings()

        # Khởi tạo game
        self.init_game()

        # Timer cho game loop
        self.game_timer = QTimer(self)
        self.game_timer.timeout.connect(self.game_loop)
        # Không start timer ngay, chờ người dùng bấm Start

        # Timer tạo bóng mới
        self.spawn_timer = QTimer(self)
        self.spawn_timer.timeout.connect(self.spawn_bubble)
        # Không start timer ngay, chờ người dùng bấm Start

    def showEvent(self, event):
        """Xử lý khi widget được hiển thị"""
        super().showEvent(event)

        # Chỉ hiển thị dialog chọn độ khó lần đầu tiên
        if not self.difficulty_selected:
            # Không tự động hiện dialog nữa, chờ nút Start
            pass

    def create_difficulty_buttons(self):
        """Tạo các nút chọn chế độ chơi hiển thị ngay từ đầu"""
        # Container cho các nút chế độ
        self.difficulty_container = QWidget(self)
        difficulty_layout = QHBoxLayout(self.difficulty_container)
        difficulty_layout.setSpacing(15)
        difficulty_layout.setContentsMargins(20, 20, 20, 20)

        # Các nút chọn chế độ
        difficulties = [
            ("time", "⏱️ Thời gian"),
            ("easy", "😊 Dễ"),
            ("medium", "😐 Vừa"),
            ("hard", "😰 Khó"),
            ("extreme", "💀 Siêu khó")
        ]

        self.difficulty_buttons = {}
        for diff_id, name in difficulties:
            button = QPushButton(name, self.difficulty_container)
            button.setFont(QFont("Arial", 14, QFont.Bold))
            button.setFixedSize(140, 50)
            button.setProperty("difficulty_id", diff_id)
            button.clicked.connect(lambda checked, d=diff_id: self.on_difficulty_button_clicked(d))

            # Style cho nút
            if diff_id == self.difficulty:  # Nút mặc định được chọn
                button.setStyleSheet("""
                    QPushButton {
                        background-color: rgba(52, 152, 219, 250);
                        color: white;
                        border: 2px solid rgba(255, 255, 255, 200);
                        border-radius: 10px;
                    }
                    QPushButton:hover {
                        background-color: rgba(52, 152, 219, 250);
                    }
                """)
            else:
                button.setStyleSheet("""
                    QPushButton {
                        background-color: rgba(52, 152, 219, 150);
                        color: white;
                        border: 2px solid rgba(255, 255, 255, 150);
                        border-radius: 10px;
                    }
                    QPushButton:hover {
                        background-color: rgba(52, 152, 219, 200);
                    }
                """)

            difficulty_layout.addWidget(button)
            self.difficulty_buttons[diff_id] = button

        # Đảm bảo container có kích thước đúng
        self.difficulty_container.adjustSize()

        # Căn giữa container
        self.center_difficulty_buttons()

    def center_difficulty_buttons(self):
        """Căn giữa các nút chọn chế độ chơi"""
        if hasattr(self, 'difficulty_container'):
            container_x = (self.width() - self.difficulty_container.width()) // 2
            container_y = (self.height() - self.difficulty_container.height()) // 2 - 80  # Cách nút Start một chút
            self.difficulty_container.move(container_x, container_y)

    def on_difficulty_button_clicked(self, difficulty):
        """Xử lý khi chọn chế độ chơi"""
        # Cập nhật độ khó được chọn
        self.difficulty = difficulty

        # Cập nhật style các nút
        for diff_id, button in self.difficulty_buttons.items():
            if diff_id == difficulty:
                button.setStyleSheet("""
                    QPushButton {
                        background-color: rgba(46, 204, 113, 250);
                        color: white;
                        border: 4px solid rgba(255, 255, 255, 255);
                        border-radius: 10px;
                        font-weight: bold;
                    }
                    QPushButton:hover {
                        background-color: rgba(46, 204, 113, 250);
                    }
                """)
            else:
                button.setStyleSheet("""
                    QPushButton {
                        background-color: rgba(52, 152, 219, 150);
                        color: white;
                        border: 2px solid rgba(255, 255, 255, 150);
                        border-radius: 10px;
                    }
                    QPushButton:hover {
                        background-color: rgba(52, 152, 219, 200);
                    }
                """)

        # Thiết lập các thông số theo độ khó
        self.setup_difficulty_settings()

    def setup_difficulty_settings(self):
        """Thiết lập thông số theo độ khó"""
        settings = {
            "time": {"lives": 999, "time_limit": 60, "speed_multiplier": 1.0, "spawn_interval": 3000},
            "easy": {"lives": 10, "time_limit": None, "speed_multiplier": 1.0, "spawn_interval": 3000},
            "medium": {"lives": 5, "time_limit": None, "speed_multiplier": 1.0, "spawn_interval": 2500},
            "hard": {"lives": 3, "time_limit": None, "speed_multiplier": 1.5, "spawn_interval": 2000},
            "extreme": {"lives": 1, "time_limit": None, "speed_multiplier": 2.0, "spawn_interval": 1500}
        }

        self.max_lives = settings[self.difficulty]["lives"]
        self.current_lives = self.max_lives
        self.time_limit = settings[self.difficulty]["time_limit"]
        self.speed_multiplier = settings[self.difficulty]["speed_multiplier"]
        self.spawn_interval = settings[self.difficulty]["spawn_interval"]

        # Cập nhật spawn timer
        if hasattr(self, 'spawn_timer'):
            self.spawn_timer.setInterval(self.spawn_interval)

    def update_ui_for_difficulty(self):
        """Cập nhật UI theo độ khó"""
        # Cập nhật hiển thị lives/time label
        if hasattr(self, 'lives_label') and hasattr(self, 'time_label'):
            if self.difficulty == "time":
                self.lives_label.setVisible(False)
                self.time_label.setVisible(True)
                self.time_label.setText(f"⏱️ {self.time_limit}")
            else:
                self.lives_label.setVisible(True)
                self.time_label.setVisible(False)
                self.lives_label.setText(f"❤️ {self.current_lives}")

    def center_start_button(self):
        """Đặt nút start ở giữa màn hình"""
        if hasattr(self, 'start_button'):
            button_x = (self.width() - self.start_button.width()) // 2
            button_y = (self.height() - self.start_button.height()) // 2
            self.start_button.move(button_x, button_y)

    def update_ui_positions(self):
        """Cập nhật vị trí tất cả UI elements theo kích thước window"""
        # Score label ở góc trên trái
        if hasattr(self, 'score_label'):
            self.score_label.move(20, 20)

        # Combo label ở dưới score label
        if hasattr(self, 'combo_label') and hasattr(self, 'score_label'):
            combo_y = self.score_label.y() + self.score_label.height() + 10
            self.combo_label.move(20, combo_y)

        # Wave label ở giữa phía trên màn hình
        if hasattr(self, 'wave_label'):
            wave_x = (self.width() - self.wave_label.width()) // 2
            self.wave_label.move(wave_x, 20)

        # Lives/Time label ở góc trên phải
        if hasattr(self, 'lives_label') and hasattr(self, 'time_label'):
            label_width = 120  # Ước tính chiều rộng
            if self.difficulty == "time":
                self.time_label.move(self.width() - label_width - 20, 20)
            else:
                self.lives_label.move(self.width() - label_width - 20, 20)

        # Center start button
        self.center_start_button()

        # Center difficulty buttons
        if hasattr(self, 'difficulty_container'):
            self.difficulty_container.adjustSize()
            self.center_difficulty_buttons()

    def center_start_button(self):
        """Đặt nút start ở giữa màn hình"""
        if hasattr(self, 'start_button'):
            button_x = (self.width() - self.start_button.width()) // 2
            button_y = (self.height() - self.start_button.height()) // 2
            self.start_button.move(button_x, button_y)

    def on_start_clicked(self):
        """Xử lý khi bấm nút Start"""
        self.difficulty_selected = True

        # Ẩn nút start và các nút chế độ
        self.start_button.hide()
        if hasattr(self, 'difficulty_container'):
            self.difficulty_container.hide()

        # Hiển thị UI game
        self.update_ui_for_difficulty()

        # Bắt đầu game
        self.start_game()

        # Start các timer
        self.game_timer.start(16)  # ~60 FPS
        self.spawn_timer.start(self.spawn_interval)
        self.score_label.show()
        self.wave_label.show()
        # lives_label và time_label sẽ được hiển thị trong update_ui_for_difficulty

        # Cập nhật vị trí UI sau khi hiển thị
        self.update_ui_positions()

    def start_game(self):
        """Bắt đầu game sau khi chọn độ khó"""
        # Reset game state
        self.reset_game()

        # Cập nhật UI
        self.update_ui_for_difficulty()

    def init_game(self):
        """Khởi tạo trạng thái game"""
        self.bubbles = []
        self.explosions = []  # Danh sách hiệu ứng nổ
        self.score = 0
        self.game_active = True

        # Biến combo
        self.combo = 0
        self.max_combo = 0
        self.last_pop_time = 0
        self.elapsed_time = 0

        # Load từ từ lessons
        self.load_words()

        # Load boss sentences
        self.load_boss_sentences()

        # UI elements với style cải thiện
        self.score_label = QLabel(f"Điểm: {self.score}", self)
        self.score_label.setFont(QFont("Arial", 20, QFont.Bold))  # Font lớn hơn
        self.score_label.setFixedWidth(280)  # Tăng chiều rộng cố định
        self.score_label.setStyleSheet("""
            color: white; 
            background-color: rgba(0,0,0,150); 
            padding: 15px; 
            border-radius: 10px;
            border: 3px solid rgba(255,255,255,200);
            min-width: 180px;
        """)
        self.score_label.move(20, 20)

        # Label cho wave
        self.wave_label = QLabel(f"Wave: {self.current_wave}", self)
        self.wave_label.setFont(QFont("Arial", 18, QFont.Bold))
        self.wave_label.setStyleSheet("""
            color: white; 
            background-color: rgba(255,165,0,180); 
            padding: 10px; 
            border-radius: 8px;
            border: 2px solid rgba(255,255,255,200);
        """)
        self.wave_label.move(20, 90)

        # Label cho mạng (ẩn nếu chế độ thời gian)
        self.lives_label = QLabel(f"❤️ {self.current_lives}", self)
        self.lives_label.setFont(QFont("Arial", 18, QFont.Bold))
        self.lives_label.setFixedSize(100, 50)  # Fix kích thước thành 100x50
        self.lives_label.setStyleSheet("""
            color: white; 
            background-color: rgba(255,0,0,150); 
            padding: 10px; 
            border-radius: 8px;
            border: 2px solid rgba(255,255,255,200);
        """)
        self.lives_label.move(250, 20)
        self.lives_label.setVisible(False)  # Ẩn mặc định

        # Label cho thời gian (chỉ hiện trong chế độ thời gian)
        self.time_label = QLabel("⏱️ 60", self)
        self.time_label.setFont(QFont("Arial", 18, QFont.Bold))
        self.time_label.setStyleSheet("""
            color: white; 
            background-color: rgba(0,100,255,150); 
            padding: 10px; 
            border-radius: 8px;
            border: 2px solid rgba(255,255,255,200);
        """)
        self.time_label.move(250, 20)
        self.time_label.setVisible(False)  # Ẩn mặc định

        # Label cho combo
        self.combo_label = QLabel("Combo: 0", self)
        self.combo_label.setFont(QFont("Arial", 16, QFont.Bold))
        self.combo_label.setStyleSheet("""
            color: white; 
            background-color: rgba(255,165,0,150); 
            padding: 8px; 
            border-radius: 8px;
            border: 2px solid rgba(255,255,255,200);
        """)
        self.combo_label.move(20, 70)
        self.combo_label.setVisible(False)  # Ẩn ban đầu

        # Nút bắt đầu game
        self.start_button = QPushButton("🎮 Bắt đầu chơi", self)
        self.start_button.setFont(QFont("Arial", 24, QFont.Bold))
        self.start_button.setFixedSize(320, 80)
        self.start_button.setStyleSheet("""
            QPushButton {
                background-color: rgba(46, 204, 113, 200);
                color: white;
                border: 3px solid rgba(255, 255, 255, 200);
                border-radius: 15px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: rgba(46, 204, 113, 250);
            }
            QPushButton:pressed {
                background-color: rgba(39, 174, 96, 200);
            }
        """)
        self.start_button.clicked.connect(self.on_start_clicked)
        # Đặt nút ở giữa màn hình
        self.center_start_button()
        self.start_button.show()

        # Tạo các nút chọn chế độ chơi
        self.create_difficulty_buttons()

        # Ẩn các UI game ban đầu
        self.score_label.hide()
        self.lives_label.hide()
        self.time_label.hide()
        self.combo_label.hide()
        self.wave_label.hide()

        # Cập nhật vị trí UI elements
        self.update_ui_positions()

    def load_words(self):
        """Load danh sách từ từ file lessons"""
        try:
            import sys
            import os
            
            # Import trực tiếp từ file
            lessons_path = os.path.join(os.path.dirname(__file__), 'data', 'lessons.py')
            spec = importlib.util.spec_from_file_location("lessons", lessons_path)
            lessons_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(lessons_module)
            
            LESSON_STRUCTURE = lessons_module.LESSON_STRUCTURE

            self.words = []
            if "vietnamese_no_tone" in LESSON_STRUCTURE:
                for lesson in LESSON_STRUCTURE["vietnamese_no_tone"]["lessons"]:
                    text = lesson["text"]
                    # Tách từ
                    words = text.split()
                    self.words.extend(words)

            # Loại bỏ trùng lặp và lọc từ ngắn
            self.words = list(set([word for word in self.words if len(word) >= 3]))

        except Exception as e:
            print(f"Lỗi load words: {e}")
            # Fallback words
            self.words = ["xin", "chao", "ban", "toi", "la", "hoc", "sinh", "troi", "dep", "xe", "dap"]

    def load_boss_sentences(self):
        """Load danh sách câu cho boss"""
        self.boss_sentences = [
            "hom nay troi dep qua",
            "ban muon di choi khong",
            "toi dang hoc tieng anh",
            "me dang nau com ngon lam",
            "ban be cua toi rat vui",
            "con cho dang chay nhanh",
            "ong gia dang cau ca vui",
            "em gai dang hat bai hat",
            "bo me dang xem tivi vui",
            "ban hoc dang lam bai tap",
            "co giao dang day hoc sinh",
            "ong ba dang uong tra ngon",
            "chau gai dang ve tranh dep",
            "bac si dang kham benh nhan",
            "thay thu cong dang sua xe",
            "co y ta dang cham soc tre",
            "cau thu dang choi bong da",
            "nau an dang lam mon ngon",
            "don dep nha cua sach se",
            "trong cay dang ra hoa dep"
        ]

    def spawn_bubble(self):
        """Tạo bóng mới với tối ưu hóa"""
        if not self.game_active:
            return

        # Không spawn nếu boss đang active hoặc đang chờ boss
        if self.boss_active or self.waiting_for_boss:
            return

        # Nếu tổng số bubble đã spawn chia hết cho 15, spawn boss
        if self.total_bubbles_spawned > 0 and self.total_bubbles_spawned % 15 == 0:
            self.waiting_for_boss = True
            self.spawn_boss()
            return

        try:
            if self.words:
                # Chọn từ ngẫu nhiên nhưng ưu tiên từ ngắn hơn ở level dễ
                if self.difficulty == "easy":
                    # Ưu tiên từ ngắn (3-5 ký tự)
                    short_words = [w for w in self.words if 3 <= len(w) <= 5]
                    if short_words:
                        word = random.choice(short_words)
                    else:
                        word = random.choice(self.words)
                elif self.difficulty == "medium":
                    # Từ trung bình (4-7 ký tự)
                    medium_words = [w for w in self.words if 4 <= len(w) <= 7]
                    if medium_words:
                        word = random.choice(medium_words)
                    else:
                        word = random.choice(self.words)
                else:
                    # Khó và cực khó: tất cả từ
                    word = random.choice(self.words)

                # Đảm bảo range hợp lệ cho x
                min_x = 100
                max_x = max(min_x + 50, self.width() - 100)  # Đảm bảo ít nhất 50px range
                x = random.randint(min_x, max_x)
                # Đảm bảo bong bóng luôn xuất hiện từ dưới màn hình
                y = self.height() + 60  # Luôn từ dưới đáy màn hình + 60px
                speed = random.uniform(0.5, 2.0) * self.speed_multiplier

                bubble = Bubble(word, x, y, speed)
                self.bubbles.append(bubble)
                self.bubbles_in_wave += 1
                self.total_bubbles_spawned += 1  # Tăng tổng số bubble đã spawn

        except Exception as e:
            print(f"Lỗi tạo bóng: {e}")

    def spawn_boss(self):
        """Tạo boss cho wave hiện tại"""
        if not self.game_active or self.boss_active:
            return

        try:
            if self.boss_sentences:
                # Chọn câu ngẫu nhiên cho boss
                boss_sentence = random.choice(self.boss_sentences)
                
                # Boss xuất hiện ở giữa màn hình, di chuyển nhanh hơn một chút
                x = self.width() // 2
                y = self.height() + 100  # Từ dưới lên
                speed = 0.5  # Tăng từ 0.3 lên 0.5 để boss di chuyển nhanh hơn
                
                boss = Bubble(boss_sentence, x, y, speed, is_boss=True)
                self.bubbles.append(boss)
                self.boss_active = True
                
                print(f"Boss xuất hiện ở wave {self.current_wave}: {boss_sentence}")

        except Exception as e:
            print(f"Lỗi tạo boss: {e}")

    def handle_boss_defeated(self):
        """Xử lý khi boss bị tiêu diệt"""
        self.boss_active = False
        self.waiting_for_boss = False  # Reset flag để tiếp tục spawn bubble
        self.total_bubbles_spawned = 0  # Reset counter để đếm lại từ đầu
        self.current_wave += 1
        self.bubbles_in_wave = 0
        self.wave_complete = True
        
        # Cập nhật wave label
        if hasattr(self, 'wave_label'):
            self.wave_label.setText(f"Wave: {self.current_wave}")
        
        print(f"Wave {self.current_wave - 1} hoàn thành! Sang wave {self.current_wave}")
        
        # Có thể thêm hiệu ứng đặc biệt hoặc thông báo ở đây

    def game_loop(self):
        """Vòng lặp game"""
        if not self.game_active:
            return

        # Cập nhật thời gian
        if self.time_limit:
            self.elapsed_time = self.start_time.secsTo(QTime.currentTime())
            remaining_time = max(0, self.time_limit - self.elapsed_time)
            self.time_label.setText(f"⏱️ {remaining_time}")

            # Kiểm tra hết thời gian
            if remaining_time <= 0:
                self.game_over("Hết thời gian!")
                return

        # Di chuyển bóng
        for bubble in self.bubbles[:]:
            bubble.move()

            # Xóa bóng bay ra khỏi màn hình và trừ mạng (trừ chế độ thời gian)
            if bubble.y < -50:
                self.bubbles.remove(bubble)
                if self.difficulty != "time":
                    self.current_lives -= 1
                    self.lives_label.setText(f"❤️ {self.current_lives}")

                    # Kiểm tra hết mạng
                    if self.current_lives <= 0:
                        self.game_over("Hết mạng!")
                        return

        # Cập nhật hiệu ứng nổ
        for explosion in self.explosions[:]:
            explosion.update()
            if explosion.is_finished():
                self.explosions.remove(explosion)

        # Cập nhật UI
        self.update()

    def game_over(self, reason):
        """Xử lý game over"""
        self.game_active = False
        self.game_timer.stop()
        self.spawn_timer.stop()

        # Hiển thị dialog game over tùy chỉnh
        dialog = GameOverDialog(reason, self.score, self)
        dialog.exec_()

        # Reset game và quay lại menu
        self.reset_game()
        self.return_to_menu()

    def return_to_menu(self):
        """Quay lại menu chọn chế độ"""
        # Reset game state hoàn toàn
        self.reset_game()

        # Ẩn UI game
        self.score_label.hide()
        self.lives_label.hide()
        self.time_label.hide()
        self.combo_label.hide()
        self.wave_label.hide()

        # Hiển thị menu
        if hasattr(self, 'difficulty_container'):
            self.difficulty_container.show()
        self.start_button.show()

        # Cập nhật style cho nút chế độ hiện tại
        self.update_difficulty_button_styles()

    def update_difficulty_button_styles(self):
        """Cập nhật style cho các nút chế độ dựa trên chế độ hiện tại"""
        if hasattr(self, 'difficulty_buttons'):
            for diff_id, button in self.difficulty_buttons.items():
                if diff_id == self.difficulty:
                    button.setStyleSheet("""
                        QPushButton {
                            background-color: rgba(46, 204, 113, 250);
                            color: white;
                            border: 4px solid rgba(255, 255, 255, 255);
                            border-radius: 10px;
                            font-weight: bold;
                        }
                        QPushButton:hover {
                            background-color: rgba(46, 204, 113, 250);
                        }
                    """)
                else:
                    button.setStyleSheet("""
                        QPushButton {
                            background-color: rgba(52, 152, 219, 150);
                            color: white;
                            border: 2px solid rgba(255, 255, 255, 150);
                            border-radius: 10px;
                        }
                        QPushButton:hover {
                            background-color: rgba(52, 152, 219, 200);
                        }
                    """)

    def reset_game(self):
        """Reset game về trạng thái ban đầu"""
        # Reset game state
        self.bubbles.clear()
        self.explosions.clear()
        self.score = 0
        self.current_word = ""
        self.current_lives = self.max_lives
        self.start_time = QTime.currentTime()
        self.elapsed_time = 0
        self.game_active = True

        # Reset combo
        self.combo = 0
        self.max_combo = 0
        self.last_pop_time = 0

        # Reset wave system
        self.current_wave = 1
        self.bubbles_in_wave = 0
        self.boss_active = False
        self.wave_complete = False
        self.total_bubbles_destroyed = 0
        self.total_bubbles_spawned = 0
        self.waiting_for_boss = False

        # Set focus để có thể gõ phím ngay lập tức
        self.setFocus()

        # Cập nhật UI theo chế độ
        if self.difficulty == "time":
            self.time_label.setText(f"⏱️ {self.time_limit}")
        else:
            self.lives_label.setText(f"❤️ {self.current_lives}")

    def paintEvent(self, event):
        """Vẽ game với tối ưu hóa"""
        try:
            painter = QPainter(self)
            painter.setRenderHint(QPainter.Antialiasing)

            # Vẽ background gradient
            gradient = QLinearGradient(0, 0, 0, self.height())
            gradient.setColorAt(0, QColor("#87CEEB"))  # Xanh trời nhạt
            gradient.setColorAt(0.5, QColor("#4682B4"))  # Xanh dương
            gradient.setColorAt(1, QColor("#1e3a5f"))  # Xanh đậm
            painter.fillRect(self.rect(), QBrush(gradient))

            # Vẽ bóng (tối ưu hóa: chỉ vẽ bóng trong vùng hiển thị)
            for bubble in self.bubbles:
                if bubble.y > -bubble.radius and bubble.y < self.height() + bubble.radius:
                    bubble.draw(painter, self.current_word)

            # Vẽ hiệu ứng nổ
            for explosion in self.explosions:
                explosion.draw(painter)

        except Exception as e:
            print(f"Lỗi vẽ game: {e}")

    def keyPressEvent(self, event):
        """Xử lý nhấn phím"""
        if not self.game_active:
            # Cho phép ESC để quay lại menu
            if event.key() == Qt.Key_Escape:
                self.return_to_menu()
            return

        key = event.text().lower()

        if key.isalpha() or key == ' ':
            # Tìm bóng có ký tự tiếp theo khớp
            target_bubble = None
            for bubble in self.bubbles:
                if not bubble.popped and bubble.typed_chars < len(bubble.word):
                    next_char = bubble.word[bubble.typed_chars].lower()
                    if next_char == key:
                        target_bubble = bubble
                        break

            if target_bubble:
                # Tăng số ký tự đã gõ đúng
                target_bubble.typed_chars += 1
                
                # Kích hoạt hiệu ứng rung
                target_bubble.shake(duration=8, intensity=2)

                # Kiểm tra nếu đã gõ xong từ
                if target_bubble.typed_chars >= len(target_bubble.word):
                    # Tính combo
                    current_time = QTime.currentTime().msecsSinceStartOfDay()
                    time_diff = current_time - self.last_pop_time

                    if time_diff < 2000:  # Trong 2 giây
                        self.combo += 1
                        self.max_combo = max(self.max_combo, self.combo)
                    else:
                        self.combo = 1

                    self.last_pop_time = current_time

                    # Tính điểm với combo bonus
                    base_score = 10
                    combo_bonus = min(self.combo * 2, 50)  # Tối đa 50 điểm bonus
                    total_score = base_score + combo_bonus

                    # Tạo hiệu ứng nổ - boss có vụ nổ hoành tráng hơn
                    if target_bubble.is_boss:
                        # Tạo nhiều explosion cho boss
                        for i in range(3):  # 3 explosion cho boss
                            offset_x = random.randint(-50, 50)
                            offset_y = random.randint(-50, 50)
                            explosion = Explosion(target_bubble.x + offset_x, target_bubble.y + offset_y)
                            self.explosions.append(explosion)
                    else:
                        # Explosion bình thường cho bubble thường
                        explosion = Explosion(target_bubble.x, target_bubble.y)
                        self.explosions.append(explosion)

                    # Bắn vỡ bóng
                    target_bubble.popped = True
                    self.bubbles.remove(target_bubble)
                    self.total_bubbles_destroyed += 1  # Tăng tổng số bubble đã tiêu diệt
                    self.score += total_score

                    # Xử lý boss defeated
                    if target_bubble.is_boss:
                        self.handle_boss_defeated()

                    # Tự động tăng độ khó dựa trên điểm
                    self.adjust_difficulty_based_on_score()

                    self.score_label.setText(f"Điểm: {self.score}")

                    # Cập nhật combo display
                    if self.combo > 1:
                        self.combo_label.setText(f"Combo: {self.combo}x")
                        self.combo_label.setVisible(True)
                    else:
                        self.combo_label.setVisible(False)

        elif event.key() == Qt.Key_Backspace:
            # Có thể implement undo, nhưng tạm thời bỏ qua
            pass

        elif event.key() == Qt.Key_Return or event.key() == Qt.Key_Enter:
            # Có thể reset tất cả, nhưng tạm thời bỏ qua
            pass

        elif event.key() == Qt.Key_Escape:
            # Tạm dừng game
            self.pause_game()

    def pause_game(self):
        """Tạm dừng game"""
        if self.game_active:
            self.game_timer.stop()
            self.spawn_timer.stop()
            self.game_active = False

            # Hiển thị dialog tạm dừng
            from PyQt5.QtWidgets import QMessageBox
            msg = QMessageBox(self)
            msg.setWindowTitle("Tạm dừng")
            msg.setText("Game đã tạm dừng\n\nNhấn OK để tiếp tục")
            msg.setStandardButtons(QMessageBox.Ok)
            msg.exec_()

        # Tiếp tục game
        self.game_timer.start(16)
        self.spawn_timer.start(self.spawn_interval)
        self.game_active = True

    def adjust_difficulty_based_on_score(self):
        """Tự động điều chỉnh độ khó dựa trên điểm số"""
        try:
            # Tăng tốc độ spawn khi đạt mốc điểm
            if self.score >= 150 and self.spawn_interval > 1500:
                self.spawn_interval = max(1500, self.spawn_interval - 100)
                self.spawn_timer.setInterval(self.spawn_interval)
            elif self.score >= 300 and self.spawn_interval > 1200:
                self.spawn_interval = max(1200, self.spawn_interval - 100)
                self.spawn_timer.setInterval(self.spawn_interval)
            elif self.score >= 500 and self.spawn_interval > 1000:
                self.spawn_interval = max(1000, self.spawn_interval - 100)
                self.spawn_timer.setInterval(self.spawn_interval)

        except Exception as e:
            print(f"Lỗi điều chỉnh độ khó: {e}")

    def mousePressEvent(self, event):
        """Set focus khi click vào màn hình để có thể gõ phím"""
        self.setFocus()
        super().mousePressEvent(event)

    def resizeEvent(self, event):
        """Xử lý khi resize window"""
        super().resizeEvent(event)
        # Cập nhật vị trí tất cả UI elements
        self.update_ui_positions()