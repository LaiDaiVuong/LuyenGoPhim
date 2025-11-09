#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Module trò chơi bắn máy bay bằng gõ phím
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QLabel, QHBoxLayout,
                           QPushButton, QApplication)
from PyQt5.QtCore import Qt, QTimer, QRectF, QRect, QPoint, QPointF, QUrl
from PyQt5.QtGui import (QPainter, QPen, QColor, QBrush, QPolygonF,
                        QPainterPath, QFont, QLinearGradient, QRadialGradient, QPixmap)
from PyQt5.QtMultimedia import QSoundEffect
import pygame
import random
import math
import os
from typing_game_effects import SpaceShip, PlayerShip, Bullet, BossShip

class SpaceTypingGame(QWidget):
    """Lớp trò chơi bắn máy bay bằng gõ phím"""
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.hide()  # Ẩn widget ngay sau khi khởi tạo
        # Không tự động setup fullscreen khi khởi tạo
        
    def setup_fullscreen(self):
        """Thiết lập cửa sổ toàn màn hình - chỉ gọi khi cần hiển thị"""
        # Lấy kích thước màn hình
        screen = QApplication.primaryScreen()
        screen_geometry = screen.availableGeometry()  # Quay lại availableGeometry()
        
        # Chỉ loại bỏ title bar nhưng giữ khả năng đóng bằng Alt+F4
        self.setWindowFlags(Qt.WindowMaximizeButtonHint | Qt.WindowCloseButtonHint)
        
        # Set background đen
        self.setStyleSheet("""
            QWidget {
                background-color: black;
                border: none;
                margin: 0px;
                padding: 0px;
            }
        """)
        
        # Thiết lập cửa sổ maximized thay vì fullscreen
        self.setGeometry(screen_geometry)
        self.setWindowState(Qt.WindowMaximized)
        self.showMaximized()
        
        # Focus vào window
        self.raise_()
        self.activateWindow()
    
    def show_game(self):
        """Hiển thị trò chơi ở chế độ toàn màn hình"""
        self.setup_fullscreen()
        self.show()
        
    def close_game(self):
        """Đóng trò chơi và ẩn cửa sổ"""
        self.hide()
        # Reset game state nếu cần
        if hasattr(self, 'game_widget'):
            self.game_widget.reset_game()
        
    def init_ui(self):
        """Khởi tạo giao diện"""
        # Thiết lập layout chính - loại bỏ margins và spacing
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)  # Loại bỏ margins
        layout.setSpacing(0)  # Loại bỏ spacing
        self.setLayout(layout)
        
        # Set background đen cho toàn bộ window
        self.setStyleSheet("background-color: black;")
        
        # Tạo widget cho trò chơi
        self.game_widget = GameWidget(self)
        layout.addWidget(self.game_widget)
        
        # Thiết lập cửa sổ
        self.setWindowTitle('Trò chơi đánh máy')
        # Thêm icon cho game window nếu chạy standalone
        try:
            from PyQt5.QtGui import QIcon
            self.setWindowIcon(QIcon("icon.ico"))
        except:
            pass

class GameWidget(QWidget):
    """Widget chính của trò chơi"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFocusPolicy(Qt.StrongFocus)
        self.setMouseTracking(True)  # Bật mouse tracking để player ship di chuyển theo mouse
        
        # Loại bỏ hoàn toàn viền và set background đen
        self.setStyleSheet("""
            QWidget {
                background-color: black;
                border: none;
                margin: 0px;
                padding: 0px;
            }
        """)
        
        # Đảm bảo widget fill toàn bộ parent
        self.setContentsMargins(0, 0, 0, 0)
        
        # Thiết lập âm thanh trước khi khởi tạo
        self.sound_enabled = True  # Điều khiển sound effects
        self.music_enabled = True  # Điều khiển nhạc nền
        
        # Khởi tạo âm thanh
        self.init_sounds()
        
        # Không phát nhạc nền ngay - chỉ phát khi bắt đầu game
        
        # Khởi tạo hiệu ứng background không gian
        self.init_space_effects()
            
        # Khởi tạo các biến cố định
        self.total_enemies_by_difficulty = {
            'easy': 20,
            'medium': 30,
            'hard': 40,
            'survival': -1  # Không giới hạn số lượng
        }
        self.difficulty_buttons = []
        self.spawn_intervals = {
            'easy': 4500,    # Tăng từ 3000ms lên 4500ms 
            'medium': 3500,  # Tăng từ 2000ms lên 3500ms
            'hard': 2000,    # Giảm xuống 2000ms - nhanh hơn để bù từ đơn
            'survival': 3500  # Tăng từ 2000ms lên 3500ms
        }
        self.word_lists = {
            'easy': ["hoc", "nha", "ban", "sach", "viet", "doc", "yeu", "hat",
                    "choi", "xem", "nghe", "nhin", "cuoi", "ngu", "chay",
                    "an", "uong", "noi", "ngoi", "dung", "di", "ve", "lai",
                    "den", "toi", "sang", "trang", "do", "xanh", "vang",
                    "tim", "hong", "cam", "den", "trang", "mau", "dep"],
            'medium': ["truong", "duong", "nguoi", "thich", "muon", "khong",
                      "hanh", "phuc", "tuong", "thang", "xuong", "nhanh",
                      "cham", "song", "bien", "nuoc", "phong", "nang",
                      "buoi", "chieu", "toi", "dem", "sang", "trua", "may",
                      "mua", "gio", "nong", "lanh", "mat", "am", "kho",
                      "uot", "cao", "thap", "lon", "nho", "gia", "tre",
                      "khoe", "yeu", "gioi", "xau", "tot", "hay", "den"],
            'hard': ["may", "hoa", "cay", "lua", "gio", "dat", "bien", "nui",
                    "song", "rung", "nha", "ban", "gia", "dinh", "tinh", "yeu", 
                    "vui", "buon", "khoc", "cuoi", "hat", "mua", "nhay", "chay",
                    "bay", "boi", "leo", "xuong", "len", "vao", "ra", "toi",
                    "ve", "di", "dung", "ngoi", "nam", "ngu", "thuc", "an",
                    "uong", "noi", "nghe", "nhin", "cam", "suy", "nghi", "hieu",
                    "biet", "hoc", "day", "doc", "viet", "tinh", "dem", "chia"],
            'survival': ["may", "hoa", "cay", "nuoc", "lua", "gio", "dat", "troi", "bien", "nui", 
                        "song", "rung", "duong", "nha", "nguoi", "tinh", "yeu", "ban", "gia", 
                        "cong", "hoc", "sach", "may", "dien", "xe", "ao", "quan", "giay", "mu",
                        "chim", "ca", "heo", "cho", "meo", "bo", "ga", "vit", "lon", "de"]
        }
        
        # Danh sách từ cho boss trong chế độ sinh tồn (từ khóa học tập & tin học)
        self.boss_words = [
            # Từ khóa học tập
            "hoc", "tap", "bai", "lop", "truong", "giao", "vien", "sinh",
            "doc", "viet", "tinh", "toan", "bai", "kiem", "tra", "thi",
            "diem", "xep", "hang", "gioi", "kha", "trung", "binh", "yeu",
            "sach", "vo", "but", "chi", "ban", "ghe", "bang", "phan",
            
            # Từ khóa tin học
            "may", "tinh", "ban", "phim", "chuot", "man", "hinh", "cpu",
            "ram", "ong", "cung", "usb", "wifi", "mang", "web", "site",
            "code", "lap", "trinh", "debug", "test", "app", "soft", "ware",
            "data", "base", "file", "folder", "save", "load", "copy", "paste",
            "click", "dong", "mo", "tat", "chay", "dung", "reset", "backup",
            
            # Từ khóa chung
            "thong", "tin", "du", "lieu", "ket", "qua", "phan", "tich",
            "giai", "phap", "van", "de", "muc", "tieu", "ke", "hoach"
        ]
        self.max_enemies_by_difficulty = {
            'easy': 5,    # Tăng từ 3 lên 5
            'medium': 7,  # Tăng từ 4 lên 7  
            'hard': 10,   # Tăng từ 5 lên 10
            'survival': 15  # Nhiều kẻ địch hơn cho chế độ sinh tồn
        }
        
        # Khởi tạo timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_game)
        
        self.spawn_timer = QTimer(self)
        self.spawn_timer.timeout.connect(self.spawn_enemy)
        
        # Khởi tạo lại trạng thái game
        self.reset_game()
    
    def reset_game(self):
        """Khởi tạo lại trò chơi"""
        # Dừng các timer nếu đang chạy
        self.timer.stop()
        self.spawn_timer.stop()
            
        # Lưu lại difficulty hiện tại trước khi reset
        current_difficulty = getattr(self, 'difficulty', 'easy')
        
        # Reset các biến trạng thái
        self.enemies = []
        self.score = 0
        self.enemies_defeated = 0
        self.game_over = False
        self.game_started = False
        self.is_paused = False
        self.difficulty = current_difficulty  # Giữ lại difficulty
        self.game_over_reason = ""  # Lý do game over
        
        # Hệ thống tăng độ khó
        self.difficulty_level = 1  # Bắt đầu ở level 1
        self.bosses_defeated = 0   # Số boss đã tiêu diệt
        self.enemy_speed_multiplier = 1.0  # Multiplier tốc độ enemy
        self.boss_hp_count = 5     # Số HP boss bắt đầu có (5 lần xuất hiện từ)
        
        # Biến đặc biệt cho chế độ sinh tồn
        self.boss_enemies = []  # Danh sách boss
        self.enemies_until_boss = 15  # Số kẻ địch còn lại đến boss
        self.current_spawn_interval = 3500  # Tăng interval cho survival từ 2000 lên 3500
        
        # Reset boss spawn flag - QUAN TRỌNG: Sửa lỗi boss không xuất hiện
        if hasattr(self, '_boss_spawned_for_level'):
            delattr(self, '_boss_spawned_for_level')
        
        # Tạo lại phi thuyền người chơi
        self.player = PlayerShip(0, 0, self)
    
    def init_sounds(self):
        """Khởi tạo các hiệu ứng âm thanh bằng pygame"""
        try:
            # Khởi tạo pygame mixer
            pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=512)
            pygame.mixer.init()
            
            # Tạo thư mục sounds nếu chưa có
            if not os.path.exists('sounds'):
                os.makedirs('sounds')
            
            # Khởi tạo các đối tượng âm thanh
            self.sounds = {}
            
            # Load các file âm thanh
            sound_files = {
                'key_press': 'sounds/key_press.wav',
                'enemy_explosion': 'sounds/enemy_explosion.wav', 
                'boss_explosion': 'sounds/boss_explosion.wav',
                'boss_appear': 'sounds/boss_appear.wav',
                'boss_damage': 'sounds/boss_damage.wav',
                'victory': 'sounds/victory.wav',
                'game_over': 'sounds/game_over.wav'
            }
            
            # Load nhạc nền
            self.background_music = {
                'menu': 'sounds/backgrond.mp3',
                'game': 'sounds/backgrond.mp3'
            }
            self.current_music = None
            self.music_volume = 0.3  # Volume nhạc nền thấp hơn sound effects
            
            for name, file_path in sound_files.items():
                if os.path.exists(file_path):
                    try:
                        self.sounds[name] = pygame.mixer.Sound(file_path)
                        # Điều chỉnh âm lượng
                        if name == 'key_press':
                            self.sounds[name].set_volume(0.2)  # Nhẹ hơn
                        elif name in ['boss_explosion', 'victory']:
                            self.sounds[name].set_volume(0.6)  # Hoành tráng hơn
                        else:
                            self.sounds[name].set_volume(0.4)  # Mức trung bình
                        print(f"Đã load âm thanh: {name}")
                    except:
                        print(f"Không thể load âm thanh: {file_path}")
                else:
                    print(f"File âm thanh không tồn tại: {file_path}")
                    
        except Exception as e:
            print(f"Không thể khởi tạo âm thanh pygame: {e}")
            self.sounds = {}
            
    def play_sound(self, sound_name):
        """Phát âm thanh"""
        if not self.sound_enabled:
            return
            
        try:
            if sound_name in self.sounds:
                # Dừng âm thanh trùng lặp để tránh lag
                self.sounds[sound_name].stop()
                self.sounds[sound_name].play()
        except Exception as e:
            print(f"Lỗi phát âm thanh {sound_name}: {e}")
    
    def play_background_music(self, music_type):
        """Phát nhạc nền"""
        if not self.music_enabled:
            return
            
        try:
            if music_type in self.background_music:
                music_file = self.background_music[music_type]
                if os.path.exists(music_file):
                    # Dừng nhạc nền hiện tại
                    pygame.mixer.music.stop()
                    
                    # Load và phát nhạc nền mới
                    pygame.mixer.music.load(music_file)
                    pygame.mixer.music.set_volume(self.music_volume)
                    pygame.mixer.music.play(-1)  # Loop vô hạn
                    self.current_music = music_type
                    print(f"Đang phát nhạc nền: {music_type}")
        except Exception as e:
            print(f"Lỗi phát nhạc nền {music_type}: {e}")
    
    def stop_background_music(self):
        """Dừng nhạc nền"""
        try:
            pygame.mixer.music.stop()
            self.current_music = None
        except Exception as e:
            print(f"Lỗi dừng nhạc nền: {e}")

    def init_space_effects(self):
        """Khởi tạo các hiệu ứng background không gian"""
        # Lấy kích thước màn hình thực tế
        screen = QApplication.primaryScreen()
        screen_size = screen.availableGeometry()
        self.max_width = max(1920, screen_size.width())
        self.max_height = max(1080, screen_size.height())
        
        # Tính toán số lượng sao dựa trên diện tích màn hình
        area_ratio = (self.max_width * self.max_height) / (1920 * 1080)
        small_stars_count = int(80 * area_ratio)
        big_stars_count = int(20 * area_ratio)
        dust_count = int(50 * area_ratio)
        
        # Danh sách các ngôi sao nhấp nháy
        self.stars = []
        for _ in range(small_stars_count):  # Số sao nhỏ tùy theo kích thước màn hình
            star = {
                'x': random.randint(0, self.max_width),  
                'y': random.randint(0, self.max_height),  
                'brightness': random.random(),  
                'twinkle_speed': random.uniform(0.01, 0.05),  
                'size': random.randint(1, 2)  
            }
            self.stars.append(star)
            
        # Thêm một số sao lớn và sáng hơn
        for _ in range(big_stars_count):  # Số sao lớn tùy theo kích thước màn hình
            star = {
                'x': random.randint(0, self.max_width),  
                'y': random.randint(0, self.max_height),  
                'brightness': random.uniform(0.7, 1.0),  # Sáng hơn
                'twinkle_speed': random.uniform(0.005, 0.02),  # Nhấp nháy chậm hơn
                'size': random.randint(3, 5),  # Lớn hơn
                'is_bright': True  # Đánh dấu sao sáng
            }
            self.stars.append(star)
        
        # Danh sách các hành tinh/thiên thể xa
        self.planets = []
        for _ in range(3):  # 3 hành tinh
            planet = {
                'x': random.randint(-200, self.max_width + 200),
                'y': random.randint(-200, self.max_height + 200), 
                'size': random.randint(50, 150),
                'color': random.choice([
                    QColor(100, 50, 150, 80),   # Tím mờ
                    QColor(150, 100, 50, 80),   # Nâu mờ  
                    QColor(50, 100, 150, 80),   # Xanh mờ
                    QColor(150, 50, 100, 80)    # Hồng mờ
                ]),
                'orbit_angle': random.uniform(0, 2 * math.pi),
                'orbit_speed': random.uniform(0.001, 0.003)
            }
            self.planets.append(planet)
        
        # Tinh vân background
        self.nebula_offset = 0
        self.nebula_colors = [
            QColor(50, 0, 100, 30),   # Tím đậm mờ
            QColor(0, 50, 100, 30),   # Xanh đậm mờ
            QColor(100, 0, 50, 30),   # Đỏ đậm mờ
        ]
        
        # Tạo nhiều lớp tinh vân với vận tốc khác nhau để tạo hiệu ứng parallax
        self.nebula_layers = []
        for i in range(6):  # 6 lớp tinh vân
            layer = {
                'offset_x': random.uniform(0, 1000),
                'offset_y': random.uniform(0, 500),
                'speed_x': random.uniform(0.2, 0.8),   # Tăng từ 0.1-0.5 lên 0.2-0.8
                'speed_y': random.uniform(0.1, 0.5),   # Tăng từ 0.05-0.3 lên 0.1-0.5
                'color': random.choice(self.nebula_colors),
                'size_multiplier': random.uniform(0.5, 2.0),
                'opacity_multiplier': random.uniform(0.3, 1.0)
            }
            self.nebula_layers.append(layer)
        
        # Sao băng thỉnh thoảng
        self.meteors = []
        self.meteor_spawn_timer = 0
        
        # Load logo làm watermark (chỉ load một lần)
        if not hasattr(self, 'logo_pixmap') or self.logo_pixmap is None:
            self.logo_pixmap = None
            try:
                if os.path.exists('logo.png'):
                    self.logo_pixmap = QPixmap('logo.png')
                    print("Đã load logo.png thành công")
                else:
                    print("Không tìm thấy logo.png")
            except Exception as e:
                print(f"Lỗi khi load logo: {e}")
                self.logo_pixmap = None
        
        # Bụi vũ trụ (particles nhỏ)
        self.space_dust = []
        for _ in range(dust_count):  # Số bụi tùy theo kích thước màn hình
            dust = {
                'x': random.randint(0, self.max_width),
                'y': random.randint(0, self.max_height),
                'speed_x': random.uniform(-0.8, 0.8),  # Tăng từ -0.5,0.5 lên -0.8,0.8
                'speed_y': random.uniform(0.5, 1.5),   # Tăng từ 0.2-1.0 lên 0.5-1.5
                'brightness': random.uniform(0.3, 0.8),
                'size': random.randint(1, 2)
            }
            self.space_dust.append(dust)

    def update_space_effects(self):
        """Cập nhật các hiệu ứng không gian"""
        # Cập nhật ngôi sao nhấp nháy
        for star in self.stars:
            star['brightness'] += star['twinkle_speed']
            if star['brightness'] >= 1.0:
                star['brightness'] = 1.0
                star['twinkle_speed'] = -abs(star['twinkle_speed'])
            elif star['brightness'] <= 0.2:
                star['brightness'] = 0.2
                star['twinkle_speed'] = abs(star['twinkle_speed'])
        
        # Cập nhật hành tinh quay quanh
        for planet in self.planets:
            planet['orbit_angle'] += planet['orbit_speed']
            if planet['orbit_angle'] > 2 * math.pi:
                planet['orbit_angle'] -= 2 * math.pi
        
        # Cập nhật tinh vân - chuyển động mượt mà
        for layer in self.nebula_layers:
            layer['offset_x'] += layer['speed_x']
            layer['offset_y'] += layer['speed_y']
            
            # Reset mượt mà khi ra khỏi vùng hiển thị
            if layer['offset_x'] > self.width() + 400:
                layer['offset_x'] = -400
            if layer['offset_y'] > self.height() + 200:
                layer['offset_y'] = -200
            
        # Tạo sao băng thỉnh thoảng
        self.meteor_spawn_timer += 1
        if self.meteor_spawn_timer > 300:  # Mỗi 5 giây (300 frame)
            if random.random() < 0.3:  # 30% cơ hội
                meteor = {
                    'x': random.randint(-100, self.width() + 100),
                    'y': -50,
                    'speed_x': random.uniform(-3, 3),    # Tăng từ -2,2 lên -3,3
                    'speed_y': random.uniform(5, 12),   # Tăng từ 3-8 lên 5-12
                    'length': random.randint(30, 80),
                    'brightness': 1.0
                }
                self.meteors.append(meteor)
            self.meteor_spawn_timer = 0
        
        # Cập nhật sao băng
        meteors_to_remove = []
        for meteor in self.meteors:
            meteor['x'] += meteor['speed_x']
            meteor['y'] += meteor['speed_y']
            meteor['brightness'] -= 0.02
            
            # Xóa sao băng đã bay khỏi màn hình
            if (meteor['y'] > self.height() + 100 or 
                meteor['brightness'] <= 0):
                meteors_to_remove.append(meteor)
        
        for meteor in meteors_to_remove:
            self.meteors.remove(meteor)
            
        # Cập nhật bụi vũ trụ
        for dust in self.space_dust:
            dust['x'] += dust['speed_x']
            dust['y'] += dust['speed_y']
            
            # Reset vị trí khi ra khỏi màn hình
            if dust['y'] > self.height() + 10:
                dust['y'] = -10
                dust['x'] = random.randint(0, self.width())
            if dust['x'] < -10:
                dust['x'] = self.width() + 10
            elif dust['x'] > self.width() + 10:
                dust['x'] = -10

    def resizeEvent(self, event):
        """Cập nhật hiệu ứng khi thay đổi kích thước màn hình"""
        super().resizeEvent(event)
        # Tái tạo toàn bộ hiệu ứng với kích thước mới
        if hasattr(self, 'stars'):
            self.init_space_effects()

    def draw_space_background(self, painter):
        """Vẽ background không gian"""
        # Đảm bảo fill toàn bộ widget không có viền
        painter.fillRect(0, 0, self.width(), self.height(), QColor(0, 0, 0))
        
        # Vẽ gradient không gian từ đen đến xanh đậm
        gradient = QLinearGradient(0, 0, 0, self.height())
        gradient.setColorAt(0, QColor(5, 5, 25))      # Đen xanh ở trên
        gradient.setColorAt(0.5, QColor(10, 5, 20))   # Tím đậm ở giữa
        gradient.setColorAt(1, QColor(5, 10, 15))     # Xanh đậm ở dưới
        painter.fillRect(0, 0, self.width(), self.height(), QBrush(gradient))
        
        # Vẽ logo watermark mờ phía sau
        self.draw_logo_watermark(painter)
        
        # Vẽ tinh vân mờ - chuyển động mượt mà với hiệu ứng gradient
        for layer in self.nebula_layers:
            # Tạo màu với độ trong suốt tùy chỉnh
            base_color = QColor(layer['color'])
            
            # Vẽ 2-3 vùng tinh vân cho mỗi lớp để tạo hiệu ứng liên tục
            for j in range(2):
                x = layer['offset_x'] + j * 600  # Khoảng cách giữa các vùng
                y = layer['offset_y'] + j * 300
                
                # Kích thước thay đổi nhẹ theo thời gian
                time_factor = (layer['offset_x'] + layer['offset_y']) * 0.01
                width = (200 + math.sin(time_factor + j) * 30) * layer['size_multiplier']
                height = (150 + math.cos(time_factor + j) * 20) * layer['size_multiplier']
                
                # Tạo gradient radial cho tinh vân
                center_x = x + width / 2
                center_y = y + height / 2
                gradient = QRadialGradient(center_x, center_y, max(width, height) / 2)
                
                # Màu ở trung tâm (đậm hơn)
                center_color = QColor(base_color)
                center_color.setAlpha(int(base_color.alpha() * layer['opacity_multiplier']))
                gradient.setColorAt(0, center_color)
                
                # Màu ở rìa (trong suốt)
                edge_color = QColor(base_color)
                edge_color.setAlpha(0)
                gradient.setColorAt(1, edge_color)
                
                painter.setBrush(QBrush(gradient))
                painter.setPen(Qt.NoPen)
                
                # Vẽ ellipse tinh vân
                painter.drawEllipse(int(x), int(y), int(width), int(height))
                
                # Thêm một ellipse bổ sung để tạo độ dày
                if j == 0:  # Chỉ cho vùng đầu tiên
                    x2 = x - 50
                    y2 = y + 30
                    width2 = width * 0.6
                    height2 = height * 0.7
                    
                    # Gradient nhỏ hơn cho lớp phụ
                    gradient2 = QRadialGradient(x2 + width2/2, y2 + height2/2, max(width2, height2) / 2)
                    center_color2 = QColor(base_color)
                    center_color2.setAlpha(int(base_color.alpha() * layer['opacity_multiplier'] * 0.5))
                    gradient2.setColorAt(0, center_color2)
                    gradient2.setColorAt(1, edge_color)
                    
                    painter.setBrush(QBrush(gradient2))
                    painter.drawEllipse(int(x2), int(y2), int(width2), int(height2))

    def draw_logo_watermark(self, painter):
        """Vẽ logo làm watermark mờ phía sau"""
        if self.logo_pixmap and not self.logo_pixmap.isNull():
            # Tính toán kích thước và vị trí logo
            screen_width = self.width()
            screen_height = self.height()
            
            # Kích thước logo (khoảng 25% chiều rộng màn hình, tối đa 350px)
            max_logo_width = min(screen_width * 0.25, 350)
            
            # Scale logo giữ tỷ lệ
            logo_scaled = self.logo_pixmap.scaledToWidth(
                int(max_logo_width), 
                Qt.SmoothTransformation
            )
            
            # Vị trí ở giữa màn hình, hơi lệch lên trên một chút
            logo_x = (screen_width - logo_scaled.width()) // 2
            logo_y = (screen_height - logo_scaled.height()) // 2 - 50
            
            # Vẽ logo với độ trong suốt vừa phải (watermark nhưng vẫn nhìn thấy)
            painter.setOpacity(0.15)  # 15% opacity - mờ nhưng vẫn thấy được
            painter.drawPixmap(logo_x, logo_y, logo_scaled)
            painter.setOpacity(1.0)  # Reset opacity về bình thường
        
        # Vẽ hành tinh xa
        for planet in self.planets:
            painter.setBrush(QBrush(planet['color']))
            painter.setPen(Qt.NoPen)
            
            # Tính toán vị trí hành tinh với quỹ đạo
            orbit_x = math.cos(planet['orbit_angle']) * 20
            orbit_y = math.sin(planet['orbit_angle']) * 10
            x = planet['x'] + orbit_x
            y = planet['y'] + orbit_y
            
            painter.drawEllipse(int(x), int(y), planet['size'], planet['size'])
            
            # Vẽ ánh sáng mờ xung quanh hành tinh
            glow_color = QColor(planet['color'])
            glow_color.setAlpha(20)
            painter.setBrush(QBrush(glow_color))
            glow_size = planet['size'] + 20
            painter.drawEllipse(int(x - 10), int(y - 10), glow_size, glow_size)
        
        # Vẽ ngôi sao
        for star in self.stars:
            # Chỉ vẽ sao trong phạm vi màn hình
            if (0 <= star['x'] <= self.width() and 
                0 <= star['y'] <= self.height()):
                
                alpha = int(255 * star['brightness'])
                
                # Sao sáng có màu khác và hiệu ứng glow
                if star.get('is_bright', False):
                    # Vẽ glow cho sao sáng
                    glow_alpha = int(80 * star['brightness'])
                    glow_color = QColor(255, 255, 200, glow_alpha)
                    painter.setBrush(QBrush(glow_color))
                    painter.setPen(Qt.NoPen)
                    glow_size = star['size'] + 4
                    painter.drawEllipse(star['x'] - 2, star['y'] - 2, glow_size, glow_size)
                    
                    # Sao chính
                    star_color = QColor(255, 255, 200, alpha)  # Vàng nhạt
                else:
                    star_color = QColor(255, 255, 255, alpha)  # Trắng thường
                
                painter.setBrush(QBrush(star_color))
                painter.setPen(Qt.NoPen)
                
                if star['size'] <= 2:
                    painter.drawRect(star['x'], star['y'], star['size'], star['size'])
                else:
                    painter.drawEllipse(star['x'], star['y'], star['size'], star['size'])
        
        # Vẽ sao băng
        for meteor in self.meteors:
            if meteor['brightness'] > 0:
                alpha = int(255 * meteor['brightness'])
                meteor_color = QColor(255, 255, 200, alpha)
                painter.setPen(QPen(meteor_color, 2))
                
                # Vẽ đuôi sao băng
                tail_x = meteor['x'] - meteor['speed_x'] * meteor['length'] / meteor['speed_y']
                tail_y = meteor['y'] - meteor['length']
                painter.drawLine(int(tail_x), int(tail_y), int(meteor['x']), int(meteor['y']))
                
                # Vẽ đầu sao băng sáng hơn
                bright_color = QColor(255, 255, 255, alpha)
                painter.setBrush(QBrush(bright_color))
                painter.setPen(Qt.NoPen)
                painter.drawEllipse(int(meteor['x'] - 2), int(meteor['y'] - 2), 4, 4)
        
        # Vẽ bụi vũ trụ
        for dust in self.space_dust:
            if (0 <= dust['x'] <= self.width() and 
                0 <= dust['y'] <= self.height()):
                
                alpha = int(255 * dust['brightness'])
                dust_color = QColor(200, 200, 255, alpha)  # Xanh nhạt
                painter.setBrush(QBrush(dust_color))
                painter.setPen(Qt.NoPen)
                
                if dust['size'] == 1:
                    painter.drawRect(int(dust['x']), int(dust['y']), 1, 1)
                else:
                    painter.drawEllipse(int(dust['x']), int(dust['y']), dust['size'], dust['size'])

    def draw_difficulty_menu(self, painter):
        """Vẽ menu chọn độ khó"""
        # Vẽ tiêu đề
        painter.setPen(QPen(Qt.white))
        painter.setFont(QFont("Arial", 20, QFont.Bold))  # Giảm từ 24 xuống 20
        title = "CHỌN ĐỘ KHÓ"
        title_rect = painter.fontMetrics().boundingRect(title)
        
        # Sử dụng kích thước thật của màn hình để center
        screen_center_x = self.width() // 2
        screen_center_y = self.height() // 2
        
        painter.drawText(
            int(screen_center_x - title_rect.width() / 2),
            int(screen_center_y - 120),
            title
        )
        
        # Vẽ các nút độ khó
        button_width = 160  # Giảm từ 180 xuống 160
        button_height = 35   # Giảm từ 45 xuống 35
        spacing = 12         # Giảm từ 15 xuống 12
        total_height = 5 * (button_height + spacing)  # 5 nút (4 độ khó + 1 exit)
        start_y = int(screen_center_y - total_height / 2)
        
        difficulty_labels = {
            'easy': 'Dễ',
            'medium': 'Trung bình', 
            'hard': 'Khó',
            'survival': 'Sinh tồn',
            'exit': 'Thoát (ESC)'  # Thêm nút thoát
        }
        
        self.difficulty_buttons = []
        for i, (difficulty, label) in enumerate(difficulty_labels.items()):
            y = start_y + i * (button_height + spacing)
            rect = QRect(
                int(screen_center_x - button_width / 2),  # Sử dụng screen_center_x
                y,
                button_width,
                button_height
            )
            
            # Vẽ nút với màu khác cho exit
            if difficulty == 'exit':
                painter.setBrush(QBrush(QColor(200, 50, 50)))  # Màu đỏ cho nút thoát
            else:
                painter.setBrush(QBrush(QColor(0, 100, 200)))  # Màu xanh cho nút game
            painter.drawRoundedRect(rect, 10, 10)
            
            # Vẽ chữ
            painter.setPen(QPen(Qt.white))
            painter.setFont(QFont("Arial", 11, QFont.Bold))  # Giảm font size
            painter.drawText(rect, Qt.AlignCenter, label)
            
            # Lưu nút để xử lý sự kiện click
            self.difficulty_buttons.append((rect, difficulty))

    def draw_game_over(self, painter):
        """Vẽ màn hình kết thúc"""
        # Vẽ overlay mờ
        overlay = QColor(0, 0, 0, 180)
        painter.fillRect(self.rect(), overlay)
        
        # Vẽ tiêu đề
        painter.setPen(QPen(Qt.white))
        painter.setFont(QFont("Arial", 32, QFont.Bold))  # Giảm font size
        
        # Kiểm tra điều kiện chiến thắng cho từng chế độ
        if self.difficulty == 'survival':
            # Chế độ sinh tồn: chỉ hiển thị điểm số khi thua
            title = "KẾT THÚC SINH TỒN!"
            subtitle = f"Tiêu diệt được {self.enemies_defeated} kẻ địch"
        elif self.enemies_defeated >= self.total_enemies_by_difficulty[self.difficulty]:
            title = "CHIẾN THẮNG!"
            subtitle = f"Hoàn thành chế độ {self.difficulty.upper()}"
        else:
            if hasattr(self, 'game_over_reason'):
                if self.game_over_reason == "collision":
                    title = "THUA CUỘC!"
                    subtitle = "Kẻ địch va chạm với bạn!"
                elif self.game_over_reason == "reached_bottom":
                    title = "THUA CUỘC!"
                    subtitle = "Kẻ địch đã tới đích!"
                else:
                    title = "THUA CUỘC!"
                    subtitle = "Hãy thử lại!"
            else:
                title = "THUA CUỘC!"
                subtitle = "Hãy thử lại!"
        
        # Vẽ tiêu đề chính
        title_rect = painter.fontMetrics().boundingRect(title)
        painter.drawText(
            int((self.width() - title_rect.width()) / 2),
            int(self.height() / 3),
            title
        )
        
        # Vẽ phụ đề
        painter.setFont(QFont("Arial", 18))
        subtitle_rect = painter.fontMetrics().boundingRect(subtitle)
        painter.drawText(
            int((self.width() - subtitle_rect.width()) / 2),
            int(self.height() / 3 + 50),
            subtitle
        )
        
        # Vẽ điểm số và thống kê
        painter.setFont(QFont("Arial", 20))
        score_text = f"Điểm số: {self.score}"
        level_text = f"Đạt Level: {self.difficulty_level}"
        boss_text = f"Boss tiêu diệt: {self.bosses_defeated}"
        
        # Tính toán vị trí để center các thống kê
        stats_y = int(self.height() / 2 + 20)
        
        score_rect = painter.fontMetrics().boundingRect(score_text)
        painter.drawText(
            int((self.width() - score_rect.width()) / 2),
            stats_y,
            score_text
        )
        
        level_rect = painter.fontMetrics().boundingRect(level_text)
        painter.drawText(
            int((self.width() - level_rect.width()) / 2),
            stats_y + 30,
            level_text
        )
        
        boss_rect = painter.fontMetrics().boundingRect(boss_text)
        painter.drawText(
            int((self.width() - boss_rect.width()) / 2),
            stats_y + 60,
            boss_text
        )
        
        # Vẽ các nút
        button_width = 180  # Giảm kích thước
        button_height = 45
        button_spacing = 15
        button_y = int(self.height() * 0.75)  # Dịch xuống thêm
        
        # Nút "Chơi lại"
        replay_rect = QRect(
            int(self.width()/2 - button_width - button_spacing/2),
            button_y,
            button_width,
            button_height
        )
        painter.fillRect(replay_rect, QColor(0, 100, 200))
        painter.setPen(QPen(Qt.white))
        painter.setFont(QFont("Arial", 14))  # Giảm font size
        painter.drawText(replay_rect, Qt.AlignCenter, "🔄 Chơi lại")
        
        # Nút "Chọn độ khó"
        difficulty_rect = QRect(
            int(self.width()/2 + button_spacing/2),
            button_y,
            button_width,
            button_height
        )
        painter.fillRect(difficulty_rect, QColor(0, 150, 100))
        painter.drawText(difficulty_rect, Qt.AlignCenter, "🏠 Menu chính")
        
        # Lưu lại các nút để xử lý sự kiện click
        self.game_over_buttons = {
            "replay": replay_rect,
            "difficulty": difficulty_rect
        }

    def mousePressEvent(self, event):
        """Xử lý sự kiện click chuột"""
        if hasattr(self, 'is_paused') and self.is_paused:
            # Xử lý click trong menu tạm dừng và các nút điều khiển
            if hasattr(self, 'pause_buttons'):
                if self.pause_buttons["continue"].contains(event.pos()):
                    # Tiếp tục game
                    self.toggle_pause()
                elif self.pause_buttons["replay"].contains(event.pos()):
                    # Chơi lại
                    self.reset_game()
                    self.game_started = True
                    self.is_paused = False
                    self.play_background_music('game')  # Phát nhạc nền game
                    self.timer.start(12)  # Tăng frame rate
                    self.spawn_timer.start(self.spawn_intervals[self.difficulty])
                elif self.pause_buttons["main_menu"].contains(event.pos()):
                    # Về menu chính
                    self.reset_game()
                    self.game_started = False
                    self.is_paused = False
                    self.stop_background_music()  # Dừng nhạc nền
                    self.update()
            # Xử lý click vào các nút điều khiển âm thanh ngay cả khi pause
            if hasattr(self, 'music_button_rect') and self.music_button_rect.contains(event.pos()):
                self.toggle_music()
            elif hasattr(self, 'sound_button_rect') and self.sound_button_rect.contains(event.pos()):
                self.toggle_sound_effects()
        elif self.game_over:
            # Xử lý click trong màn hình game over
            if hasattr(self, 'game_over_buttons'):
                if self.game_over_buttons["replay"].contains(event.pos()):
                    # Chơi lại với cùng độ khó
                    self.reset_game()
                    self.game_started = True
                    self.game_over = False
                    self.play_background_music('game')  # Phát nhạc nền game
                    self.timer.start(12)  # Tăng frame rate
                    self.spawn_timer.start(self.spawn_intervals[self.difficulty])
                elif self.game_over_buttons["difficulty"].contains(event.pos()):
                    # Quay lại màn hình chọn độ khó
                    self.reset_game()
                    self.game_started = False
                    self.game_over = False
                    self.stop_background_music()  # Dừng nhạc nền
                    self.update()
        elif not self.game_started:
            # Xử lý click vào nút độ khó hoặc nút thoát
            for rect, difficulty in self.difficulty_buttons:
                if rect.contains(event.pos()):
                    if difficulty == 'exit':
                        # Thoát game
                        self.close_game()
                        if hasattr(self.parent(), 'close'):
                            self.parent().close()
                        return
                    else:
                        # Bắt đầu game với độ khó đã chọn
                        self.difficulty = difficulty
                        self.game_started = True
                        self.play_background_music('game')  # Bắt đầu phát nhạc nền
                        self.timer.start(12)  # Tăng frame rate từ 16ms (60fps) lên 12ms (~83fps)
                        self.spawn_timer.start(self.spawn_intervals[difficulty])
        elif self.game_started and not self.game_over:
            # Xử lý click vào các nút điều khiển khi đang chơi
            if hasattr(self, 'pause_button_rect') and self.pause_button_rect.contains(event.pos()):
                self.toggle_pause()
            elif hasattr(self, 'music_button_rect') and self.music_button_rect.contains(event.pos()):
                self.toggle_music()
            elif hasattr(self, 'sound_button_rect') and self.sound_button_rect.contains(event.pos()):
                self.toggle_sound_effects()

    def paintEvent(self, event):
        """Vẽ trò chơi"""
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Đảm bảo fill hoàn toàn widget với màu đen trước
        painter.fillRect(0, 0, self.width(), self.height(), QColor(0, 0, 0))
        
        # Vẽ background không gian
        self.draw_space_background(painter)
        
        if not self.game_started and not self.game_over:
            # Hiển thị menu chọn độ khó
            self.draw_difficulty_menu(painter)
            return
            
        # Cập nhật vị trí phi thuyền người chơi
        self.player.x = self.width() / 2
        self.player.y = self.height() - 100
        
        # Vẽ thông tin trò chơi đơn giản
        painter.setPen(QPen(Qt.white))
        painter.setFont(QFont("Arial", 16))
        
        if self.difficulty == 'survival':
            # Chế độ sinh tồn: hiển thị điểm và level
            info_text = f"Điểm: {self.score}  |  Level: {self.difficulty_level}"
        else:
            # Các chế độ khác: chỉ hiển thị điểm
            info_text = f"Điểm: {self.score}"
            
        painter.drawText(20, 30, info_text)
        
        # Vẽ 3 nút điều khiển: music, sound, pause (từ trái sang phải)
        icon_button_width = 40  # Nút icon nhỏ hơn
        pause_button_width = 100  # Nút pause rộng hơn
        button_height = 30
        button_spacing = 10
        total_width = icon_button_width * 2 + pause_button_width + button_spacing * 2
        start_x = self.width() - total_width - 20
        button_y = 10
        
        # Nút nhạc nền (bên trái cùng)
        self.music_button_rect = QRect(start_x, button_y, icon_button_width, button_height)
        music_color = QColor(40, 120, 40, 180) if self.music_enabled else QColor(120, 40, 40, 180)
        painter.setBrush(music_color)
        painter.setPen(QPen(QColor(200, 200, 200), 2))
        painter.drawRoundedRect(self.music_button_rect, 5, 5)
        painter.setPen(QPen(Qt.white))
        painter.setFont(QFont("Arial", 14, QFont.Bold))
        music_icon = "🎵" if self.music_enabled else "🎵"
        painter.drawText(self.music_button_rect, Qt.AlignCenter, music_icon)
        
        # Nút sound effects (giữa)
        sound_x = start_x + icon_button_width + button_spacing
        self.sound_button_rect = QRect(sound_x, button_y, icon_button_width, button_height)
        sound_color = QColor(40, 120, 40, 180) if self.sound_enabled else QColor(120, 40, 40, 180)
        painter.setBrush(sound_color)
        painter.drawRoundedRect(self.sound_button_rect, 5, 5)
        sound_icon = "🔊" if self.sound_enabled else "🔇"
        painter.drawText(self.sound_button_rect, Qt.AlignCenter, sound_icon)
        
        # Nút tạm dừng (bên phải cùng)
        pause_x = sound_x + icon_button_width + button_spacing
        self.pause_button_rect = QRect(pause_x, button_y, pause_button_width, button_height)
        painter.setBrush(QColor(60, 60, 60, 180))
        painter.setPen(QPen(QColor(200, 200, 200), 2))
        painter.drawRoundedRect(self.pause_button_rect, 5, 5)
        painter.setPen(QPen(Qt.white))
        painter.setFont(QFont("Arial", 10, QFont.Bold))
        painter.drawText(self.pause_button_rect, Qt.AlignCenter, "⏸ Pause")
        
        # Vẽ phi thuyền người chơi
        self.player.draw(painter)
        
        # Vẽ kẻ địch
        for enemy in self.enemies:
            enemy.draw(painter)
            
        if self.game_over:
            # Hiển thị màn hình kết thúc
            self.draw_game_over(painter)
        elif hasattr(self, 'is_paused') and self.is_paused:
            # Hiển thị menu tạm dừng
            self.draw_pause_menu(painter)
            
    def update_game(self):
        """Cập nhật trạng thái trò chơi"""
        # Luôn cập nhật hiệu ứng không gian cho đẹp
        self.update_space_effects()
        
        if self.game_over or not self.game_started or (hasattr(self, 'is_paused') and self.is_paused):
            return
            
        # Cập nhật kẻ địch
        for enemy in self.enemies[:]:
            enemy.update(self.width() / 2, self.height() - 100)
            
            # Kiểm tra va chạm với phi thuyền người chơi
            dx = enemy.x - self.player.x
            dy = enemy.y - self.player.y
            distance = math.sqrt(dx * dx + dy * dy)
            
            if distance < enemy.size + self.player.size:
                # Kẻ địch chạm vào phi thuyền người chơi - Game Over
                self.game_over = True
                self.game_over_reason = "collision"
                self.timer.stop()
                self.spawn_timer.stop()
                self.stop_background_music()  # Dừng nhạc nền
                
                # Phát âm thanh game over
                self.play_sound('game_over')
                
                break
            
            # Kiểm tra va chạm với đáy màn hình
            if enemy.y >= self.height() - 50:
                self.game_over = True
                self.game_over_reason = "reached_bottom"
                self.timer.stop()
                self.spawn_timer.stop()
                self.stop_background_music()  # Dừng nhạc nền
                
                # Phát âm thanh game over
                self.play_sound('game_over')
                
                break
                
        # Cập nhật phi thuyền người chơi
        self.player.update()
        
        # Kiểm tra va chạm đạn với kẻ địch
        self.check_bullet_collisions()
        
        self.update()  # Cập nhật giao diện
        
    def check_bullet_collisions(self):
        """Kiểm tra va chạm giữa đạn và kẻ địch"""
        for bullet in self.player.bullets[:]:
            # Chỉ kiểm tra va chạm với mục tiêu của đạn
            if bullet.target_enemy and bullet.target_enemy in self.enemies:
                enemy = bullet.target_enemy
                # Tính khoảng cách giữa đạn và kẻ địch mục tiêu
                dx = bullet.x - enemy.x
                dy = bullet.y - enemy.y
                distance = math.sqrt(dx * dx + dy * dy)
                
                # Nếu đạn chạm vào kẻ địch mục tiêu
                if distance < enemy.size + bullet.size:
                    # Tạo vụ nổ nhỏ cho đạn
                    bullet.exploding = True
                    
                    # Kiểm tra xem có phải viên đạn cuối cùng không
                    if enemy.current_word == "" and not enemy.exploding:  # Nếu từ đã được gõ hết và chưa phát nổ
                        # Xử lý boss
                        if hasattr(enemy, 'is_boss') and enemy.is_boss:
                            if enemy.take_damage():  # Boss chết
                                print(f"Boss chết! HP: {enemy.hp}, exploding: {enemy.exploding}")  # Debug
                                enemy.exploding = True
                                self.enemies_defeated += 1
                                self.score += 50  # Bonus cho boss
                                
                                # Tăng độ khó sau khi tiêu diệt boss
                                self.increase_difficulty()
                                
                                # Kiểm tra điều kiện win cho các chế độ khác survival
                                if (self.difficulty != 'survival' and 
                                    self.enemies_defeated >= self.total_enemies_by_difficulty[self.difficulty]):
                                    self.game_over = True
                                    self.game_over_reason = "victory"
                                    self.timer.stop()
                                    self.spawn_timer.stop()
                                    self.stop_background_music()  # Dừng nhạc nền
                                    
                                    # Phát âm thanh chiến thắng
                                    self.play_sound('victory')
                                    print(f"CHIẾN THẮNG! Đã tiêu diệt {self.enemies_defeated} enemies và boss!")
                                
                                # Phát âm thanh boss nổ
                                self.play_sound('boss_explosion')
                                
                                # Không giảm boss counter khi giết boss
                            else:
                                print(f"Boss còn sống! HP: {enemy.hp}, đổi từ mới")  # Debug
                                # Boss còn sống, đổi sang từ mới (chỉ 1 từ)
                                new_word = random.choice(self.boss_words)
                                
                                enemy.word = new_word
                                enemy.current_word = new_word
                                enemy.typed_word = ""
                                
                                # Phát âm thanh boss bị damage
                                self.play_sound('boss_damage')
                        else:
                            # Kẻ địch thông thường phát nổ và biến mất
                            enemy.exploding = True
                            self.enemies_defeated += 1
                            
                            # Phát âm thanh kẻ địch nổ
                            self.play_sound('enemy_explosion')
                            
                        # Giảm counter cho boss (chỉ trong chế độ sinh tồn)
                        if self.difficulty == 'survival':
                            self.enemies_until_boss -= 1        # Xóa kẻ địch đã bị phá hủy hoàn toàn khỏi danh sách
        # Boss có vụ nổ dài hơn (90 frame) nên cần thời gian xóa khác nhau
        enemies_to_remove = []
        for enemy in self.enemies:
            if enemy.exploding:
                if hasattr(enemy, 'is_boss') and enemy.is_boss:
                    # Boss nổ 90 frame
                    if enemy.explosion_frame > 90:
                        enemies_to_remove.append(enemy)
                else:
                    # Tàu thường nổ 30 frame
                    if enemy.explosion_frame > 30:
                        enemies_to_remove.append(enemy)
        
        for enemy in enemies_to_remove:
            self.enemies.remove(enemy)
    
    def increase_difficulty(self):
        """Tăng độ khó sau khi tiêu diệt boss"""
        self.difficulty_level += 1
        self.bosses_defeated += 1
        
        # Reset flag để có thể spawn boss tiếp theo - QUAN TRỌNG
        if hasattr(self, '_boss_spawned_for_level'):
            delattr(self, '_boss_spawned_for_level')
            print(f"Boss spawn flag reset after defeating boss #{self.bosses_defeated}")  # Debug
        
        # Tăng tốc độ enemy thêm 15% mỗi level
        self.enemy_speed_multiplier += 0.15
        
        # Tăng số HP của boss thêm 1 mỗi level (5->6->7->8...)
        self.boss_hp_count += 1
        
        # Giảm spawn interval để enemy xuất hiện nhanh hơn (tối thiểu 1500ms)
        if hasattr(self, 'current_spawn_interval'):
            self.current_spawn_interval = max(1500, self.current_spawn_interval - 200)
            self.spawn_timer.setInterval(self.current_spawn_interval)
        
        print(f"Độ khó tăng! Level: {self.difficulty_level}, Speed: {self.enemy_speed_multiplier:.1f}x, Boss HP: {self.boss_hp_count}, Spawn: {getattr(self, 'current_spawn_interval', 'N/A')}ms")
        
    def spawn_enemy(self):
        """Tạo thêm kẻ địch mới"""
        # Đếm số kẻ địch còn sống (không bao gồm kẻ địch đang phát nổ)
        alive_enemies = [enemy for enemy in self.enemies if not enemy.exploding]
        
        # Kiểm tra xem có boss đang sống không
        has_alive_boss = any(hasattr(enemy, 'is_boss') and enemy.is_boss for enemy in alive_enemies)
        
        # Nếu có boss đang sống, không spawn thêm tàu thường
        if has_alive_boss:
            return
        
        # Chỉ spawn kẻ địch mới nếu số lượng kẻ địch sống còn ít hơn giới hạn
        if len(alive_enemies) < self.max_enemies_by_difficulty[self.difficulty]:
            # Kiểm tra xem có cần spawn boss không
            should_spawn_boss = False
            
            if self.difficulty == 'survival':
                # Chế độ sinh tồn: Boss cứ 15 enemies
                if (self.enemies_defeated > 0 and 
                    self.enemies_defeated % 15 == 0 and 
                    not hasattr(self, '_boss_spawned_for_level')):
                    should_spawn_boss = True
                    self.enemies_until_boss = 15  # Reset counter
                # Hoặc nếu đã spawn boss ở level cũ, cho phép spawn boss mới
                elif (hasattr(self, '_boss_spawned_for_level') and 
                      self.enemies_defeated > self._boss_spawned_for_level and
                      self.enemies_defeated % 15 == 0):
                    should_spawn_boss = True
                    self.enemies_until_boss = 15  # Reset counter
            else:
                # Các chế độ khác: Boss sau khi tiêu diệt hết enemies trong chế độ đó
                boss_spawn_threshold = self.total_enemies_by_difficulty[self.difficulty]
                if (self.enemies_defeated > 0 and 
                    self.enemies_defeated % boss_spawn_threshold == 0 and 
                    not hasattr(self, '_boss_spawned_for_level')):
                    should_spawn_boss = True
                # Hoặc nếu đã spawn boss ở level cũ, cho phép spawn boss mới
                elif (hasattr(self, '_boss_spawned_for_level') and 
                      self.enemies_defeated > self._boss_spawned_for_level and
                      self.enemies_defeated % boss_spawn_threshold == 0):
                    should_spawn_boss = True
            
            if should_spawn_boss:
                # Spawn boss
                print(f"Spawning boss! Enemies defeated: {self.enemies_defeated}, Difficulty: {self.difficulty}")  # Debug
                self.spawn_boss()
                self._boss_spawned_for_level = self.enemies_defeated
                
                # Tăng độ khó trong chế độ sinh tồn
                if self.difficulty == 'survival':
                    self.increase_survival_difficulty()
            else:
                # Spawn kẻ địch thông thường
                word = random.choice(self.word_lists[self.difficulty])
                x = random.randint(50, self.width() - 50)
                # Tạo màu ngẫu nhiên cho kẻ địch
                enemy_colors = [
                    QColor(255, 100, 100),  # Đỏ nhạt
                    QColor(100, 255, 100),  # Lục nhạt
                    QColor(100, 100, 255),  # Lam nhạt
                    QColor(255, 255, 100),  # Vàng
                    QColor(255, 100, 255),  # Hồng
                    QColor(100, 255, 255),  # Xanh ngọc
                ]
                enemy_color = random.choice(enemy_colors)
                enemy = SpaceShip(x, -50, word, enemy_color)
                
                # Áp dụng speed multiplier chung
                enemy.speed *= self.enemy_speed_multiplier
                
                # Chế độ khó: thêm speed bonus vì sử dụng từ đơn
                if self.difficulty == 'hard':
                    enemy.speed *= 1.8  # Tăng thêm 80% tốc độ cho chế độ khó
                
                self.enemies.append(enemy)
                
    def spawn_boss(self):
        """Tạo boss với từ tiếng Việt không dấu"""
        # Boss chỉ sử dụng 1 từ nhưng có HP tăng theo level
        word = random.choice(self.boss_words)
        
        x = self.width() // 2  # Boss xuất hiện ở giữa màn hình
        boss = BossShip(x, -100, word, hp=self.boss_hp_count)
        
        # Boss cũng di chuyển nhanh hơn (nhưng chậm hơn enemy thường một chút)
        boss.speed *= (self.enemy_speed_multiplier * 0.8)
        
        # Chế độ khó: Boss cũng nhanh hơn
        if self.difficulty == 'hard':
            boss.speed *= 1.5  # Tăng thêm 50% tốc độ cho boss ở chế độ khó
        
        self.enemies.append(boss)
        
        # Phát âm thanh boss xuất hiện
        self.play_sound('boss_appear')
        
        print(f"Boss xuất hiện với từ: {word} (HP: {self.boss_hp_count})")  # Debug
        
    def increase_survival_difficulty(self):
        """Tăng độ khó cho chế độ sinh tồn"""
        if self.difficulty == 'survival':
            # Giảm spawn interval (tăng tốc độ spawn)
            self.current_spawn_interval = max(1000, self.current_spawn_interval - 200)
            # Tăng số lượng kẻ địch tối đa
            self.max_enemies_by_difficulty['survival'] = min(25, self.max_enemies_by_difficulty['survival'] + 2)
            
            # Cập nhật timer
            self.spawn_timer.stop()
            self.spawn_timer.start(self.current_spawn_interval)
            print(f"Độ khó tăng: interval={self.current_spawn_interval}, max_enemies={self.max_enemies_by_difficulty['survival']}")  # Debug
            
    def keyPressEvent(self, event):
        """Xử lý sự kiện nhấn phím"""
        # Xử lý phím ESC
        if event.key() == Qt.Key_Escape:
            if self.game_started and not self.game_over:
                self.toggle_pause()
            else:
                # Nếu đang ở menu hoặc game over, thoát game
                self.close_game()
                if hasattr(self.parent(), 'close'):
                    self.parent().close()
            return
            
        # Thêm phím thoát khẩn cấp Alt+F4 hoặc Ctrl+Q
        if (event.key() == Qt.Key_F4 and event.modifiers() == Qt.AltModifier) or \
           (event.key() == Qt.Key_Q and event.modifiers() == Qt.ControlModifier):
            self.close_game()
            if hasattr(self.parent(), 'close'):
                self.parent().close()
            return
            
        if self.game_over or not self.game_started or self.is_paused:
            return
            
        # Lấy ký tự được nhấn
        text = event.text()
        if not text:
            return
            
        # Kiểm tra từng kẻ địch
        for enemy in self.enemies[:]:
            if enemy.try_shoot(text):
                self.score += 10  # Tăng điểm khi gõ đúng
                
                # Phát âm thanh gõ phím đúng
                self.play_sound('key_press')
                
                # Bắn đạn từ phi thuyền người chơi đến kẻ địch
                self.player.shoot(enemy.x, enemy.y, enemy.current_word, enemy)
                
                # Không phát âm thanh bắn đạn để giảm lag
                
                # Không làm cho kẻ địch phát nổ ngay lập tức nữa
                # Kẻ địch chỉ phát nổ khi viên đạn cuối cùng chạm vào
                break  # Chỉ xử lý một kẻ địch mỗi lần nhấn phím
    
    def toggle_pause(self):
        """Chuyển đổi trạng thái tạm dừng"""
        if not hasattr(self, 'is_paused'):
            self.is_paused = False
            
        self.is_paused = not self.is_paused
        
        if self.is_paused:
            # Tạm dừng game
            self.timer.stop()
            self.spawn_timer.stop()
        else:
            # Tiếp tục game
            self.timer.start(16)
            if self.difficulty in self.spawn_intervals:
                self.spawn_timer.start(self.spawn_intervals[self.difficulty])
        
        self.update()  # Cập nhật giao diện
    
    def toggle_music(self):
        """Bật/tắt nhạc nền"""
        self.music_enabled = not self.music_enabled
        
        if not self.music_enabled:
            # Tắt nhạc nền
            self.stop_background_music()
        else:
            # Bật lại nhạc nền nếu đang trong game
            if self.game_started and not self.game_over:
                self.play_background_music('game')
                
        self.update()  # Cập nhật giao diện để thay đổi màu nút
    
    def toggle_sound_effects(self):
        """Bật/tắt sound effects"""
        self.sound_enabled = not self.sound_enabled
        self.update()  # Cập nhật giao diện để thay đổi màu nút
    
    def draw_pause_menu(self, painter):
        """Vẽ menu tạm dừng với 3 nút"""
        # Vẽ overlay mờ
        overlay = QColor(0, 0, 0, 180)
        painter.fillRect(self.rect(), overlay)
        
        # Vẽ tiêu đề tạm dừng
        painter.setPen(QPen(Qt.white))
        painter.setFont(QFont("Arial", 24, QFont.Bold))  # Giảm xuống 24
        title = "TẠM DỪNG"
        title_rect = painter.fontMetrics().boundingRect(title)
        
        # Sử dụng kích thước thật của màn hình để center
        screen_center_x = self.width() // 2
        screen_center_y = self.height() // 2
        
        painter.drawText(
            int(screen_center_x - title_rect.width() / 2),
            int(screen_center_y - 60),
            title
        )
        
        # Vẽ 3 nút menu
        button_width = 160  # Giảm thêm
        button_height = 40   # Giảm thêm
        button_spacing = 12  # Giảm thêm
        start_x = int(screen_center_x - button_width / 2)
        start_y = int(screen_center_y - 20)
        
        # Danh sách nút
        buttons = [
            ("continue", "▶ Tiếp tục", QColor(0, 150, 0)),
            ("replay", "🔄 Chơi lại", QColor(0, 100, 200)),
            ("main_menu", "🏠 Menu chính", QColor(150, 50, 0))
        ]
        
        self.pause_buttons = {}
        
        for i, (key, text, color) in enumerate(buttons):
            y = start_y + i * (button_height + button_spacing)
            rect = QRect(start_x, y, button_width, button_height)
            
            # Vẽ nút
            painter.setBrush(color)
            painter.setPen(QPen(Qt.white, 2))
            painter.drawRoundedRect(rect, 10, 10)
            
            # Vẽ chữ  
            painter.setPen(QPen(Qt.white))
            painter.setFont(QFont("Arial", 12, QFont.Bold))  # Giảm font size
            painter.drawText(rect, Qt.AlignCenter, text)
            
            # Lưu nút để xử lý click
            self.pause_buttons[key] = rect
        
        # Vẽ 3 nút điều khiển âm thanh ở góc trên phải: music, sound, pause
        icon_button_width = 40  # Nút icon nhỏ hơn
        pause_button_width = 100  # Nút pause rộng hơn
        audio_button_height = 30
        audio_button_spacing = 10
        total_audio_width = icon_button_width * 2 + pause_button_width + audio_button_spacing * 2
        audio_start_x = self.width() - total_audio_width - 20
        audio_y = 10
        
        # Nút nhạc nền (bên trái cùng)
        self.music_button_rect = QRect(audio_start_x, audio_y, icon_button_width, audio_button_height)
        music_color = QColor(40, 120, 40, 180) if self.music_enabled else QColor(120, 40, 40, 180)
        painter.setBrush(music_color)
        painter.setPen(QPen(QColor(200, 200, 200), 2))
        painter.drawRoundedRect(self.music_button_rect, 5, 5)
        painter.setPen(QPen(Qt.white))
        painter.setFont(QFont("Arial", 14, QFont.Bold))
        music_icon = "🎵" if self.music_enabled else "🎵"
        painter.drawText(self.music_button_rect, Qt.AlignCenter, music_icon)
        
        # Nút sound effects (giữa)
        sound_x = audio_start_x + icon_button_width + audio_button_spacing
        self.sound_button_rect = QRect(sound_x, audio_y, icon_button_width, audio_button_height)
        sound_color = QColor(40, 120, 40, 180) if self.sound_enabled else QColor(120, 40, 40, 180)
        painter.setBrush(sound_color)
        painter.drawRoundedRect(self.sound_button_rect, 5, 5)
        sound_icon = "🔊" if self.sound_enabled else "🔇"
        painter.drawText(self.sound_button_rect, Qt.AlignCenter, sound_icon)
        
        # Nút tạm dừng (bên phải cùng, để tương thích)
        pause_x = sound_x + icon_button_width + audio_button_spacing
        self.pause_button_rect = QRect(pause_x, audio_y, pause_button_width, audio_button_height)
        painter.setBrush(QColor(60, 60, 60, 180))
        painter.setPen(QPen(QColor(200, 200, 200), 2))
        painter.drawRoundedRect(self.pause_button_rect, 5, 5)
        painter.setPen(QPen(Qt.white))
        painter.setFont(QFont("Arial", 10, QFont.Bold))
        painter.drawText(self.pause_button_rect, Qt.AlignCenter, "⏸ Pause")
        
        # Hướng dẫn ESC
        painter.setPen(QPen(QColor(200, 200, 200)))
        painter.setFont(QFont("Arial", 11))  # Giảm font size
        esc_hint = "ESC: Tiếp tục"
        esc_rect = painter.fontMetrics().boundingRect(esc_hint)
        painter.drawText(
            int(screen_center_x - esc_rect.width() / 2),
            start_y + 3 * (button_height + button_spacing) + 20,
            esc_hint
        )
    
    def mouseMoveEvent(self, event):
        """Xử lý di chuyển chuột để player ship theo chuột"""
        if self.game_started and not self.game_over and not self.is_paused:
            # Giới hạn vị trí y của player ship (không cho lên quá cao)
            target_x = event.x()
            target_y = max(event.y(), self.height() * 0.6)  # Không cho lên quá 60% màn hình
            
            # Giới hạn vị trí x trong màn hình
            target_x = max(20, min(target_x, self.width() - 20))
            
            self.player.set_target_position(target_x, target_y)
        
        super().mouseMoveEvent(event)