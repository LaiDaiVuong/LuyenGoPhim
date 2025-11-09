#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module trò chơi Nhảy lên nào! bằng gõ phím - Phiên bản đơn giản
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QHBoxLayout,
                           QPushButton, QApplication, QFrame, QDialog, QButtonGroup,
                           QRadioButton, QDialogButtonBox, QGridLayout, QSpacerItem, QSizePolicy,
                           QGraphicsDropShadowEffect)
from PyQt5.QtCore import Qt, QTimer, QRectF, QPointF, QPropertyAnimation, QEasingCurve, QTime
from PyQt5.QtGui import (QPainter, QPen, QColor, QBrush, QFont, QRadialGradient, QLinearGradient, QPixmap, QIcon)
import random
import math
import os
import importlib.util
import time

class Platform:
    """Lớp đại diện cho một thanh ngang chứa từ"""
    def __init__(self, word, x, y, speed=1):
        self.word = word
        self.x = x
        self.y = y
        self.speed = speed
        self.height = 40
        self.width = 300
        self.typed_chars = 0  # Số ký tự đã gõ đúng
        self.completed = False  # Đã hoàn thành gõ từ này
        self.last_standing_time = None  # Thời điểm cuối cùng player đứng trên platform này

    def move(self):
        """Di chuyển thanh xuống dưới"""
        # Di chuyển khi có tốc độ (bao gồm cả thanh không có từ như base platform)
        if self.speed and self.speed != 0:
            self.y += self.speed

    def is_off_screen(self, screen_height):
        """Kiểm tra thanh đã trôi hết màn hình chưa"""
        # Consider a platform off-screen only when its top is beyond the bottom plus its height
        return self.y > (screen_height + self.height)

class Player:
    """Lớp đại diện cho nhân vật chính"""
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 30
        self.height = 40
        self.velocity_y = 0  # Tốc độ dọc
        self.gravity = 0.5
        self.jump_power = -12  # Lực nhảy
        self.on_ground = False
    # self.target_x = None
    # self.horizontal_speed = 8
    # self.pending_jump = False
        self.color = QColor("#FF5722")

    def jump(self):
        """Nhảy lên"""
        if self.on_ground:
            self.velocity_y = self.jump_power
            self.on_ground = False

    def update(self):
        """Cập nhật vị trí nhân vật"""
        # Nếu đang đứng trên mặt đất thì giữ vị trí, không áp dụng trọng lực
        if self.on_ground:
            self.velocity_y = 0
            return
        # Áp dụng trọng lực
        self.velocity_y += self.gravity
        self.y += self.velocity_y

    def draw(self, painter):
        """Vẽ nhân vật"""
        # Vẽ thân hình
        gradient = QLinearGradient(self.x, self.y, self.x, self.y + self.height)
        gradient.setColorAt(0, self.color)
        gradient.setColorAt(1, QColor(self.color.red() - 50, self.color.green() - 50, self.color.blue() - 50))

        painter.setBrush(QBrush(gradient))
        painter.setPen(QPen(Qt.white, 2))
        painter.drawRoundedRect(int(self.x), int(self.y), self.width, self.height, 5, 5)

        # Vẽ đầu
        head_size = 20
        head_x = self.x + (self.width - head_size) / 2
        head_y = self.y - head_size + 5
        painter.drawEllipse(int(head_x), int(head_y), head_size, head_size)

        # Vẽ mắt
        eye_size = 4
        eye_y = head_y + 8
        left_eye_x = head_x + 6
        right_eye_x = head_x + 10
        painter.setBrush(QBrush(Qt.white))
        painter.drawEllipse(int(left_eye_x), int(eye_y), eye_size, eye_size)
        painter.drawEllipse(int(right_eye_x), int(eye_y), eye_size, eye_size)

class JumpTypingGame(QWidget):
    """Trò chơi Nhảy lên nào! bằng gõ phím"""

    def __init__(self):
        super().__init__()
        self.setFocusPolicy(Qt.StrongFocus)

        # Thiết lập kích thước tối thiểu
        self.setMinimumSize(800, 600)

        # Lưu kích thước màn hình
        self.screen_width = 800
        self.screen_height = 600

        # Khởi tạo dữ liệu từ
        self.load_words()

        # Biến game
        self.score = 0
        self.game_active = False
        self.game_over = False

        # Nhân vật ở giữa dưới màn hình
        self.player = Player(self.screen_width // 2 - 15, self.screen_height - 100)  # Giảm khoảng cách từ đáy

        # Timer cho game loop
        self.game_timer = QTimer()
        self.game_timer.timeout.connect(self.game_loop)
        self.game_timer.setInterval(16)  # ~60 FPS

    # Timer tạo thanh mới
        self.spawn_timer = QTimer()
        self.spawn_timer.timeout.connect(self.spawn_next_platform)
        self.spawn_timer.setInterval(3000)  # Tạo thanh mới mỗi 3 giây

        # Cấu hình độ khó mặc định và mappings
        self.difficulty = "normal"
        self.difficulty_settings = {
            "easy": {"spawn_interval": 4000, "platform_speed": 0.7},
            "normal": {"spawn_interval": 3000, "platform_speed": 1.2},
            "hard": {"spawn_interval": 2000, "platform_speed": 1.8}
        }
        # Default platform fall speed
        self.platform_fall_speed = self.difficulty_settings[self.difficulty]["platform_speed"]

        # Thiết lập UI
        self.setup_ui()

        # Cập nhật kích thước màn hình
        self.update_screen_size()

        # Hiện menu chọn độ khó khi khởi động
        self.show_difficulty_menu()

        # Đảm bảo window nhận focus
        self.setFocus()

    def resizeEvent(self, event):
        """Xử lý sự kiện thay đổi kích thước cửa sổ"""
        super().resizeEvent(event)
        self.update_screen_size()

    def update_screen_size(self):
        """Cập nhật kích thước màn hình hiện tại"""
        self.screen_width = self.width()
        self.screen_height = self.height()  # Full widget height (no control panel)

        # Cập nhật vị trí nhân vật
        if hasattr(self, 'player') and self.player:
            self.player.x = self.screen_width // 2 - self.player.width // 2
        # Recenter the difficulty menu and score display
        if hasattr(self, 'difficulty_menu') and self.difficulty_menu:
            self.difficulty_menu.move((self.screen_width - self.difficulty_menu.width()) // 2,
                                      (self.screen_height - self.difficulty_menu.height()) // 2)
        if hasattr(self, 'score_display') and self.score_display:
            self.score_display.move(20, 20)
        if hasattr(self, 'game_over_panel') and self.game_over_panel:
            self.game_over_panel.move((self.screen_width - self.game_over_panel.width()) // 2,
                                      (self.screen_height - self.game_over_panel.height()) // 2)
        if hasattr(self, 'difficulty_label') and self.difficulty_label:
            self.difficulty_label.move(self.game_area.width() - self.difficulty_label.width() - 10, 20)

    def load_words(self):
        """Tải danh sách từ tiếng Việt không dấu có nghĩa"""
        try:
            # Import module lessons
            spec = importlib.util.spec_from_file_location("lessons", "data/lessons.py")
            lessons_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(lessons_module)

            # Lấy từ từ section vietnamese_no_tone
            self.all_words = []

            if hasattr(lessons_module, 'LESSON_STRUCTURE'):
                lesson_structure = lessons_module.LESSON_STRUCTURE
                if "vietnamese_no_tone" in lesson_structure:
                    for lesson in lesson_structure["vietnamese_no_tone"]["lessons"]:
                        if 'text' in lesson:
                            # Tách text thành các từ
                            words = lesson['text'].split()
                            self.all_words.extend(words)

            # Loại bỏ từ trùng lặp và từ quá ngắn
            self.all_words = list(set(word for word in self.all_words if len(word) >= 3))

        except Exception as e:
            print(f"Lỗi tải từ: {e}")
            self.all_words = ["xin", "chao", "ban", "be", "viet", "nam", "hom", "nay", "troi", "dep"]

    def setup_ui(self):
        """Thiết lập giao diện"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Khu vực game
        self.game_area = GameArea(self)
        layout.addWidget(self.game_area, 1)

        # Hiển thị điểm trong khu vực game (góc trái)
        self.score_display = QLabel(f"Điểm: {self.score}", self.game_area)
        self.score_display.setFont(QFont("Arial", 14, QFont.Bold))
        self.score_display.setStyleSheet(
            "background-color: rgba(0,0,0,140); color: white; padding: 6px 10px; border-radius: 8px;"
        )
        self.score_display.setFixedHeight(36)
        self.score_display.adjustSize()
        self.score_display.move(20, 20)

        # Menu chọn độ khó (nằm trong khu vực game)
        self.difficulty_menu = QFrame(self)
        self.difficulty_menu.setObjectName("difficultyMenu")
        self.difficulty_menu.setStyleSheet("background: rgba(255,255,255,0.95); border-radius: 16px;")
        self.difficulty_menu.setFixedSize(420, 240)
        # center will be set on resize/update
        self.difficulty_menu.setVisible(True)

        menu_layout = QVBoxLayout(self.difficulty_menu)
        menu_layout.setContentsMargins(30, 30, 30, 30)
        menu_layout.setSpacing(20)

        title = QLabel("Chọn độ khó để bắt đầu")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Arial", 18, QFont.Bold))
        menu_layout.addWidget(title)

        self.difficulty_group = QButtonGroup(self.difficulty_menu)
        diff_layout = QHBoxLayout()
        self.diff_easy = QRadioButton("Dễ")
        self.diff_normal = QRadioButton("Thường")
        self.diff_hard = QRadioButton("Khó")
        self.diff_normal.setChecked(True)
        self.difficulty_group.addButton(self.diff_easy, 0)
        self.difficulty_group.addButton(self.diff_normal, 1)
        self.difficulty_group.addButton(self.diff_hard, 2)
        diff_layout.addWidget(self.diff_easy)
        diff_layout.addWidget(self.diff_normal)
        diff_layout.addWidget(self.diff_hard)
        menu_layout.addLayout(diff_layout)

        self.start_game_button = QPushButton("Bắt đầu")
        self.start_game_button.setObjectName("startGameButton")
        self.start_game_button.setFixedHeight(40)
        self.start_game_button.clicked.connect(self.handle_start_game)
        self.start_game_button.setStyleSheet(
            "background-color: #4CAF50; color: white; font-weight: bold; border-radius: 8px;"
        )
        menu_layout.addWidget(self.start_game_button)

        # Remove control panel; show in-game difficulty label instead
        self.difficulty_label = QLabel("Độ khó: Thường", self.game_area)
        self.difficulty_label.setFont(QFont("Arial", 12, QFont.Bold))
        self.difficulty_label.setStyleSheet("color: white; background: rgba(0,0,0,100); padding: 6px 10px; border-radius: 8px;")
        self.difficulty_label.adjustSize()
        self.difficulty_label.move(self.width() - self.difficulty_label.width() - 10, 20)

        # Đảm bảo menu nằm trên cùng
        # Shadow and nicer styling
        shadow = QGraphicsDropShadowEffect(self.difficulty_menu)
        shadow.setBlurRadius(28)
        shadow.setXOffset(0)
        shadow.setYOffset(8)
        shadow.setColor(QColor(0, 0, 0, 160))
        self.difficulty_menu.setGraphicsEffect(shadow)
        self.difficulty_menu.raise_()

        # Create in-game Game Over panel (hidden by default)
        self.game_over_panel = QFrame(self.game_area)
        self.game_over_panel.setObjectName("gameOverPanel")
        self.game_over_panel.setFixedSize(420, 220)
        self.game_over_panel.setStyleSheet("background: rgba(255,255,255,0.98); border-radius: 12px;")
        go_layout = QVBoxLayout(self.game_over_panel)
        go_layout.setContentsMargins(30, 20, 30, 20)
        go_layout.setSpacing(18)

        go_title = QLabel("Game Over")
        go_title.setFont(QFont("Arial", 28, QFont.Bold))
        go_title.setAlignment(Qt.AlignCenter)
        go_layout.addWidget(go_title)

        # Buttons: Play Again and Back to Menu
        buttons_layout = QHBoxLayout()
        self.play_again_button = QPushButton("Chơi lại")
        self.play_again_button.setFixedHeight(40)
        self.play_again_button.setStyleSheet("background:#4CAF50; color:white; border-radius:8px; font-weight:bold;")
        self.play_again_button.clicked.connect(self.handle_play_again_current_difficulty)
        self.back_to_menu_button = QPushButton("Quay lại")
        self.back_to_menu_button.setFixedHeight(40)
        self.back_to_menu_button.setStyleSheet("background:#f44336; color:white; border-radius:8px; font-weight:bold;")
        self.back_to_menu_button.clicked.connect(self.handle_back_to_menu)
        buttons_layout.addWidget(self.play_again_button)
        buttons_layout.addWidget(self.back_to_menu_button)
        go_layout.addLayout(buttons_layout)

        # Center and hide initially
        self.game_over_panel.move((self.screen_width - self.game_over_panel.width()) // 2,
                                  (self.screen_height - self.game_over_panel.height()) // 2)
        self.game_over_panel.setVisible(False)

    def handle_start_game(self):
        # Lấy độ khó
        diff_id = self.difficulty_group.checkedId()
        if diff_id == 0:
            self.difficulty = "easy"
        elif diff_id == 1:
            self.difficulty = "normal"
        else:
            self.difficulty = "hard"
        self.difficulty_menu.setVisible(False)
        # Áp dụng thiết lập độ khó
        settings = self.difficulty_settings.get(self.difficulty, self.difficulty_settings["normal"])
        self.spawn_timer.setInterval(settings["spawn_interval"])
        self.platform_fall_speed = settings["platform_speed"]
        self.start_game()
        # Update difficulty label
        if hasattr(self, 'difficulty_label') and self.difficulty_label:
            self.difficulty_label.setText(f"Độ khó: {self.difficulty.capitalize()}")
            self.difficulty_label.adjustSize()
            self.difficulty_label.move(self.game_area.width() - self.difficulty_label.width() - 10, 20)

    def show_difficulty_menu(self):
        self.difficulty_menu.setVisible(True)
        self.difficulty_menu.raise_()
        self.setFocus()
        self.game_area.setFocus()
        # Re-center after showing
        self.update_screen_size()

    # Khi game over, hiện lại menu chọn độ khó
    def game_over_func(self):
        self.game_over = True
        self.game_timer.stop()
        self.spawn_timer.stop()
        self.game_active = False
        # Show in-game Game Over panel
        if hasattr(self, 'game_over_panel'):
            self.game_over_panel.setVisible(True)
            self.game_over_panel.raise_()

    def toggle_game(self):
        """Bắt đầu hoặc dừng game"""
        if not self.game_active:
            self.start_game()
        else:
            self.pause_game()

    def start_game(self):
        """Bắt đầu game"""
        self.game_active = True
        self.game_over = False
        self.score = 0
        self.platforms = []

    # control panel removed: no text to update
        self.update_score_display()

        # Tạo thanh cơ sở để nhân vật đứng
        base_platform = Platform("", self.screen_width // 2 - 125, self.screen_height - 60, 0)  # Tăng lên gần đáy hơn
        # Base platform initially considered 'stood on' so we track when player leaves
        base_platform.last_standing_time = time.time()
        self.platforms.append(base_platform)

        # Tạo ít nhất 1 platform có từ để gõ khi bắt đầu game
        word = random.choice(self.all_words)
        random_x = random.randint(50, self.screen_width - 300 - 50)
        self.platforms.append(Platform(word, random_x, -50, self.platform_fall_speed))

        # Nhân vật đứng trên thanh cơ sở
        self.player = Player(self.screen_width // 2 - 15, base_platform.y - 40)
        self.player.on_ground = True
        self.last_typing_time = time.time()
        # Reset score display
        if hasattr(self, 'score_display') and self.score_display:
            self.score_display.setText(f"Điểm: {self.score}")

        # Khởi động timers
        self.game_timer.start()
        self.spawn_timer.start()
        self.game_area.update()
        # Hide game over panel if visible
        if hasattr(self, 'game_over_panel'):
            self.game_over_panel.setVisible(False)
        self.setFocus()  # Đảm bảo window nhận focus để nhận key events
        self.game_area.setFocus()

    def pause_game(self):
        """Tạm dừng game"""
        self.game_active = False
    # control panel removed: no text to update
        self.game_timer.stop()
        self.spawn_timer.stop()

    def update_score_display(self):
        """Cập nhật hiển thị điểm số"""
        # Update both control panel label and in-game display
        if hasattr(self, 'score_label') and self.score_label:
            self.score_label.setText(f"Điểm: {self.score}")
        if hasattr(self, 'score_display') and self.score_display:
            self.score_display.setText(f"Điểm: {self.score}")

    def game_loop(self):
        # Game over nếu nhân vật rơi xuống đáy màn hình
        if self.player.y + self.player.height > self.screen_height:
            self.game_over_func()
            return
        """Vòng lặp game chính"""
        if not self.game_active or self.game_over:
            return

    # Cập nhật nhân vật
        self.player.update()

        # Cập nhật tất cả thanh
        for idx, platform in enumerate(self.platforms[:]):
            # Platform đầu tiên (nền) chỉ trôi khi player không đứng trên nữa hoặc sau 5s không đứng lên
            if idx == 0 and platform.word == "":
                player_on_base = (
                    self.player.y + self.player.height == platform.y and
                    self.player.x + self.player.width > platform.x and
                    self.player.x < platform.x + platform.width
                )
                now = time.time()
                if player_on_base:
                    platform.last_standing_time = now
                # Nếu player đã nhảy lên platform khác và đã ra khỏi base hơn 5s, hoặc 5s không gõ
                if (not player_on_base and platform.last_standing_time is not None and (now - platform.last_standing_time) > 5) or (now - getattr(self, 'last_typing_time', now) > 5):
                    platform.speed = self.platform_fall_speed
                else:
                    platform.speed = 0
            # Nếu base platform đang trôi và player đang đứng trên nó, kéo player theo
            if idx == 0 and platform.word == "" and platform.speed != 0:
                if self.player.y + self.player.height == platform.y:
                    # Kéo player lên theo tốc độ của platform
                    self.player.y += platform.speed
            platform.move()
            # Kiểm tra thanh trôi hết màn hình
            if platform.is_off_screen(self.screen_height):
                if platform.word and not platform.completed:
                    self.game_over_func()
                    return
                self.platforms.remove(platform)

        # Kiểm tra va chạm với các thanh
        landed = False
        for platform in self.platforms:
            # Nếu platform đã hoàn thành và player đang ở đúng giữa platform, cho phép đứng lên
            if platform.completed:
                px_center = self.player.x + self.player.width // 2
                pf_left = platform.x
                pf_right = platform.x + platform.width
                # Player center nằm trong platform
                if (pf_left <= px_center <= pf_right and
                    abs((self.player.y + self.player.height) - platform.y) <= 10 and
                    self.player.velocity_y >= 0):
                    self.player.y = platform.y - self.player.height
                    self.player.velocity_y = 0
                    self.player.on_ground = True
                    landed = True
                    break
            # Nếu chưa hoàn thành, xử lý va chạm như cũ
            elif (self.player.y + self.player.height >= platform.y and
                  self.player.y + self.player.height <= platform.y + platform.height + 10 and
                  self.player.x + self.player.width > platform.x and
                  self.player.x < platform.x + platform.width and
                  self.player.velocity_y > 0):
                self.player.y = platform.y - self.player.height
                self.player.velocity_y = 0
                self.player.on_ground = True
                landed = True
                break
        if not landed:
            self.player.on_ground = False

        # Cập nhật giao diện
        self.game_area.update()

    def spawn_next_platform(self):
        """Tạo thanh tiếp theo ở vị trí ngẫu nhiên"""
        if not self.game_active or self.game_over:
            return

        # Chọn từ ngẫu nhiên
        word = random.choice(self.all_words)

        # Vị trí x ngẫu nhiên
        random_x = random.randint(50, self.screen_width - 300 - 50)

        # Tạo thanh mới ở trên cùng màn hình
        platform = Platform(word, random_x, -50, self.platform_fall_speed)
        self.platforms.append(platform)

    def game_over_func(self):
        """Game over"""
        self.game_over = True
        self.game_timer.stop()
        self.spawn_timer.stop()
        self.game_active = False

        # Show in-game Game Over panel
        if hasattr(self, 'game_over_panel'):
            self.game_over_panel.setVisible(True)
            self.game_over_panel.raise_()

    def handle_play_again_current_difficulty(self):
        # Hide panel and restart game with current difficulty
        if hasattr(self, 'game_over_panel'):
            self.game_over_panel.setVisible(False)
        self.start_game()

    def handle_back_to_menu(self):
        # Hide panel and show difficulty menu
        if hasattr(self, 'game_over_panel'):
            self.game_over_panel.setVisible(False)
        self.show_difficulty_menu()

    def keyPressEvent(self, event):
        """Xử lý sự kiện nhấn phím"""
        # Xử lý phím đặc biệt
        if event.key() == Qt.Key_Escape:
            # Thoát fullscreen khi nhấn Escape
            if self.isFullScreen():
                self.showNormal()
            return

        if not self.game_active or self.game_over:
            return

        text = event.text()
        if not text:
            return

        # Process each character individually (supports paste/multi-char events)
        for ch in text:
            key_char = ch.lower()

            # Cập nhật thời gian gõ cuối cùng
            self.last_typing_time = time.time()

            # Tìm thanh đang active: ưu tiên platform đang được gõ dở (typed_chars > 0)
            active_platform = None
            for platform in self.platforms:
                if platform.word and not platform.completed and platform.typed_chars > 0:
                    active_platform = platform
                    break

            # Nếu không có platform đang gõ, chọn platform có ký tự tiếp theo khớp (ưu tiên) hoặc bottom-most
            if not active_platform:
                candidates = [p for p in self.platforms if p.word and not p.completed]
                if candidates:
                    # Try to find candidates whose next expected char matches the key_char
                    matching = []
                    for p in candidates:
                        if p.typed_chars < len(p.word) and p.word[p.typed_chars] == key_char:
                            matching.append(p)
                    if matching:
                        # If multiple, choose the bottom-most (largest y)
                        active_platform = max(matching, key=lambda p: p.y)
                    else:
                        # Fallback: choose the bottom-most overall
                        active_platform = max(candidates, key=lambda p: p.y)

            # Kiểm tra ký tự gõ trên platform đã chọn
            if active_platform:
                # An extra guard against index error
                if active_platform.typed_chars < len(active_platform.word):
                    expected_char = active_platform.word[active_platform.typed_chars]
                    if key_char == expected_char:
                        active_platform.typed_chars += 1
                        if active_platform.typed_chars >= len(active_platform.word):
                            active_platform.completed = True
                            # Đưa nhân vật đến giữa và trên platform ngay lập tức
                            center_x = active_platform.x + active_platform.width // 2 - self.player.width // 2
                            center_x = max(0, min(center_x, self.screen_width - self.player.width))
                            self.player.x = center_x
                            self.player.y = active_platform.y - self.player.height
                            self.player.velocity_y = 0
                            self.player.on_ground = True
                            self.score += len(active_platform.word)
                            self.update_score_display()
                    # Nếu gõ sai thì không tăng typed_chars (yêu cầu nhập lại đúng ký tự tại vị trí này)
                    else:
                        # for now, do nothing on wrong keystroke
                        pass

class GameArea(QWidget):
    """Khu vực vẽ game"""

    def __init__(self, parent):
        super().__init__(parent)
        self.game = parent
        self.setMinimumSize(800, 600)
        self.setFocusPolicy(Qt.NoFocus)  # Không nhận focus để parent nhận key events

    def paintEvent(self, event):
        """Vẽ game"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Vẽ nền
        painter.fillRect(0, 0, self.width(), self.height(), QColor("#f0f0f0"))

        # Vẽ nền gradient cho game
        gradient = QLinearGradient(0, 0, 0, self.height())
        gradient.setColorAt(0, QColor("#87CEEB"))  # Xanh trời
        gradient.setColorAt(1, QColor("#98FB98"))  # Xanh lá nhạt
        painter.setBrush(QBrush(gradient))
        painter.setPen(Qt.NoPen)
        painter.drawRect(0, 0, self.width(), self.height())

        # Vẽ các thanh
        if hasattr(self.game, "platforms") and self.game.platforms:
            for platform in self.game.platforms:
                self.draw_platform(painter, platform)

        # Vẽ nhân vật
        if hasattr(self.game, "player") and self.game.player:
            self.draw_player(painter, self.game.player)

        # Vẽ thông báo game over
        if hasattr(self.game, "game_over") and self.game.game_over:
            self.draw_game_over(painter)

    def draw_platform(self, painter, platform):
        """Vẽ thanh"""
        # Gradient cho thanh
        gradient = QLinearGradient(0, platform.y, 0, platform.y + platform.height)
        if not platform.word:  # Thanh cơ sở
            gradient.setColorAt(0, QColor("#795548"))
            gradient.setColorAt(1, QColor("#5D4037"))
        elif platform.completed:  # Thanh đã hoàn thành
            gradient.setColorAt(0, QColor("#4CAF50"))
            gradient.setColorAt(1, QColor("#2E7D32"))
        else:  # Thanh đang gõ
            gradient.setColorAt(0, QColor("#FF9800"))
            gradient.setColorAt(1, QColor("#F57C00"))

        painter.setBrush(QBrush(gradient))
        painter.setPen(QPen(Qt.white, 2))
        painter.drawRoundedRect(int(platform.x), int(platform.y), platform.width, platform.height, 5, 5)

        # Vẽ từ nếu có
        if platform.word:
            self.draw_word_on_platform(painter, platform)

    def draw_word_on_platform(self, painter, platform):
        """Vẽ từ trên thanh"""
        font = QFont("Arial", 14, QFont.Bold)
        painter.setFont(font)

        # Tính tổng width của toàn bộ text
        total_width = painter.fontMetrics().width(platform.word)

        # Tính vị trí bắt đầu để căn giữa thanh
        x_start = platform.x + (platform.width - total_width) / 2
        y_center = platform.y + platform.height / 2 + 5

        # Vẽ từng ký tự
        current_x = x_start
        for i, char in enumerate(platform.word):
            if i < platform.typed_chars:
                # Phần đã gõ đúng: màu xanh
                painter.setPen(QPen(QColor("#4CAF50"), 2))
            else:
                # Phần chưa gõ: màu trắng
                painter.setPen(QPen(Qt.white, 2))

            # Vẽ ký tự
            char_width = painter.fontMetrics().width(char)
            painter.drawText(int(current_x), int(y_center), char)
            current_x += char_width

    def draw_player(self, painter, player):
        """Vẽ nhân vật"""
        player.draw(painter)

    def draw_game_over(self, painter):
        """Vẽ màn hình game over"""
        # Nền mờ
        painter.setBrush(QBrush(QColor(0, 0, 0, 150)))
        painter.setPen(Qt.NoPen)
        painter.drawRect(0, 0, self.width(), self.height())

        # Text Game Over
        painter.setPen(QPen(Qt.white, 3))
        font = QFont("Arial", 36, QFont.Bold)
        painter.setFont(font)
        painter.drawText(self.width() // 2 - 100, self.height() // 2, "Game Over!")

if __name__ == "__main__":
    import sys

    # Tạo ứng dụng Qt
    app = QApplication(sys.argv)

    # Thiết lập style cho ứng dụng
    app.setStyle("Fusion")

    # Tạo cửa sổ game
    game_window = JumpTypingGame()
    game_window.setWindowTitle("🎮 Nhảy lên nào! - Trò chơi gõ phím")
    game_window.showFullScreen()

    # Chạy ứng dụng
    sys.exit(app.exec_())