from PyQt5.QtCore import Qt, QRectF, QPointF
from PyQt5.QtGui import (QPainter, QPen, QColor, QBrush, QPolygonF,
                        QPainterPath, QFont, QLinearGradient, QRadialGradient)
import random
import math

class SpaceShip:
    """Lớp phi thuyền cơ bản"""
    def __init__(self, x, y, word="", color=Qt.white):
        self.x = x
        self.y = y
        self.word = word
        self.current_word = word
        self.typed_word = ""
        self.color = color
        self.size = 30
        self.destroyed = False
        self.explosion_frame = 0
        self.exploding = False
        self.ready_to_explode = False
        self.speed = random.uniform(1.5, 2.8)  # Tăng tốc độ từ 1.0-2.0 lên 1.5-2.8
        
    def update(self, target_x, target_y):
        if not self.destroyed and not self.exploding:
            dx = target_x - self.x
            dy = target_y - self.y
            distance = math.sqrt(dx * dx + dy * dy)
            
            if distance > 0:
                dx = dx / distance
                dy = dy / distance
                self.x += dx * self.speed
                self.y += dy * self.speed * 0.5

    def try_shoot(self, char):
        if self.destroyed or self.exploding:
            return False

        if self.current_word.startswith(char):
            self.typed_word += char
            self.current_word = self.current_word[1:]
            if not self.current_word:
                self.ready_to_explode = True
            return True
        return False

    def draw(self, painter):
        if self.destroyed:
            return

        if self.exploding:
            self.draw_explosion(painter)
            return

        painter.save()
        painter.translate(self.x, self.y)

        # Draw glow effect
        glow = QRadialGradient(0, 0, self.size * 1.5)
        color = QColor(self.color)
        glow.setColorAt(0, color.lighter(150))
        glow.setColorAt(0.5, color.lighter(120))
        glow.setColorAt(1, QColor(0, 0, 0, 0))
        painter.setBrush(glow)
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(-self.size, -self.size, self.size*2, self.size*2)

        # Draw realistic spaceship body - oval main hull
        hull_width = self.size * 1.6
        hull_height = self.size * 1.2
        gradient = QLinearGradient(0, -hull_height/2, 0, hull_height/2)
        gradient.setColorAt(0, color.lighter(150))
        gradient.setColorAt(0.5, color)
        gradient.setColorAt(1, color.darker(120))
        painter.setBrush(gradient)
        painter.setPen(QPen(color.lighter(180), 1))
        painter.drawEllipse(QRectF(-hull_width/2, -hull_height/2, hull_width, hull_height))

        # Draw cockpit/bridge - smaller oval at front
        cockpit_width = self.size * 0.8
        cockpit_height = self.size * 0.6
        cockpit_gradient = QLinearGradient(0, -self.size*0.8, 0, -self.size*0.2)
        cockpit_gradient.setColorAt(0, QColor(100, 150, 255, 150))  # Blue-ish cockpit
        cockpit_gradient.setColorAt(1, QColor(50, 100, 200, 100))
        painter.setBrush(cockpit_gradient)
        painter.setPen(QPen(QColor(150, 180, 255), 1))
        painter.drawEllipse(QRectF(-cockpit_width/2, -self.size*0.8, cockpit_width, cockpit_height))

        # Draw wings/fins
        wing_path = QPainterPath()
        # Left wing
        wing_path.moveTo(-self.size*0.6, -self.size*0.2)
        wing_path.lineTo(-self.size*1.2, self.size*0.1)
        wing_path.lineTo(-self.size*0.9, self.size*0.4)
        wing_path.lineTo(-self.size*0.6, self.size*0.2)
        wing_path.closeSubpath()
        
        # Right wing
        wing_path.moveTo(self.size*0.6, -self.size*0.2)
        wing_path.lineTo(self.size*1.2, self.size*0.1)
        wing_path.lineTo(self.size*0.9, self.size*0.4)
        wing_path.lineTo(self.size*0.6, self.size*0.2)
        wing_path.closeSubpath()
        
        wing_gradient = QLinearGradient(0, -self.size*0.2, 0, self.size*0.4)
        wing_gradient.setColorAt(0, color.lighter(130))
        wing_gradient.setColorAt(1, color.darker(110))
        painter.setBrush(wing_gradient)
        painter.setPen(QPen(color.lighter(150), 1))
        painter.drawPath(wing_path)

        # Draw engine exhaust/thrusters
        exhaust_width = self.size * 0.3
        exhaust_height = self.size * 0.4
        exhaust_gradient = QRadialGradient(0, self.size*0.7, exhaust_width)
        exhaust_gradient.setColorAt(0, QColor(255, 100, 0, 200))  # Orange center
        exhaust_gradient.setColorAt(0.5, QColor(255, 50, 0, 150))  # Red middle
        exhaust_gradient.setColorAt(1, QColor(100, 0, 0, 0))  # Transparent edge
        painter.setBrush(exhaust_gradient)
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(QRectF(-exhaust_width/2, self.size*0.5, exhaust_width, exhaust_height))

        # Draw word
        if self.word:
            font = QFont("Arial", 12, QFont.Bold)
            painter.setFont(font)
            
            # Draw dark background for words
            bg_width = 84
            bg_height = 50
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor(0, 0, 0, 180))  # Semi-transparent black background
            painter.drawRoundedRect(-42, -47, bg_width, bg_height, 5, 5)
            
            # Draw typed part
            if self.typed_word:
                painter.setPen(Qt.NoPen)
                gradient = QLinearGradient(-40, -45, 40, -25)
                gradient.setColorAt(0, QColor(0, 255, 0, 80))  # More visible green
                gradient.setColorAt(1, QColor(0, 200, 0, 30))
                painter.setBrush(gradient)
                painter.drawRoundedRect(-42, -47, 84, 24, 5, 5)
                painter.setPen(QPen(QColor(50, 255, 50)))  # Brighter green
                painter.drawText(-40, -45, 80, 20, Qt.AlignCenter, self.typed_word)
            
            # Draw remaining part
            if self.current_word:
                painter.setPen(Qt.NoPen)
                gradient = QLinearGradient(-40, -30, 40, -10)
                gradient.setColorAt(0, QColor(255, 255, 255, 80))  # More visible white
                gradient.setColorAt(1, QColor(200, 200, 200, 30))
                painter.setBrush(gradient)
                painter.drawRoundedRect(-42, -32, 84, 24, 5, 5)
                painter.setPen(QPen(QColor(255, 255, 255)))  # Pure white text
                painter.drawText(-40, -30, 80, 20, Qt.AlignCenter, self.current_word)

        painter.restore()

    def draw_explosion(self, painter):
        painter.save()
        painter.translate(self.x, self.y)
        
        progress = min(1.0, self.explosion_frame / 60.0)
        opacity = 1.0 - progress
        painter.setOpacity(opacity)
        
        size_multiplier = 1 + progress
        glow = QRadialGradient(0, 0, self.size * (2 + progress))
        color = QColor(255, 200, 0)
        glow.setColorAt(0, color)
        glow.setColorAt(0.5, QColor(255, 100, 0))
        glow.setColorAt(1, QColor(0, 0, 0, 0))
        
        painter.setBrush(glow)
        painter.setPen(Qt.NoPen)
        size = self.size * size_multiplier
        rect = QRectF(-size, -size, size*2, size*2)
        painter.drawEllipse(rect)
        
        self.explosion_frame += 1
        if self.explosion_frame >= 60:
            self.destroyed = True
            self.explosion_frame = 0
            
        painter.restore()

class PlayerShip(SpaceShip):
    def __init__(self, x, y, game_widget=None):
        super().__init__(x, y, "", Qt.blue)
        self.bullets = []
        self.game_widget = game_widget
        self.target_x = x
        self.target_y = y
        self.movement_speed = 8  # Tốc độ di chuyển smooth
        
    def set_target_position(self, target_x, target_y):
        """Đặt vị trí mục tiêu để di chuyển đến"""
        self.target_x = target_x
        self.target_y = target_y
        
    def update(self):
        # Smooth movement toward target position
        dx = self.target_x - self.x
        dy = self.target_y - self.y
        distance = math.sqrt(dx*dx + dy*dy)
        
        if distance > 2:  # Chỉ di chuyển nếu khoảng cách > 2 pixels
            move_factor = min(self.movement_speed / distance, 1.0)
            self.x += dx * move_factor
            self.y += dy * move_factor
        
        for bullet in self.bullets[:]:
            bullet.update()
            # Xóa đạn nếu bay ra khỏi màn hình hoặc đã phát nổ quá lâu
            if self.game_widget:
                if (bullet.y < -10 or bullet.x < -10 or bullet.x > self.game_widget.width() + 10 or
                    (bullet.exploding and bullet.explosion_frame > 20)):
                    self.bullets.remove(bullet)
            else:
                if (bullet.y < -10 or bullet.x < -10 or bullet.x > 800 or
                    (bullet.exploding and bullet.explosion_frame > 20)):
                    self.bullets.remove(bullet)
                
    def draw(self, painter):
        painter.save()
        painter.translate(self.x, self.y)
        
        # Draw engine glow behind ship
        glow = QRadialGradient(0, self.size*0.8, self.size * 1.2)
        glow.setColorAt(0, QColor(0, 150, 255, 180))  # Blue engine glow
        glow.setColorAt(0.5, QColor(0, 100, 255, 100))
        glow.setColorAt(1, QColor(0, 0, 0, 0))
        painter.setBrush(glow)
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(QRectF(-self.size*1.2, 0, self.size*2.4, self.size*1.6))
        
        # Draw main hull - sleek forward-pointing design
        hull_path = QPainterPath()
        hull_path.moveTo(0, -self.size*1.2)  # Sharp nose
        hull_path.lineTo(self.size*0.6, -self.size*0.3)  # Right upper hull
        hull_path.lineTo(self.size*0.8, self.size*0.3)   # Right side
        hull_path.lineTo(self.size*0.4, self.size*0.8)   # Right rear
        hull_path.lineTo(0, self.size*0.6)               # Center rear
        hull_path.lineTo(-self.size*0.4, self.size*0.8)  # Left rear
        hull_path.lineTo(-self.size*0.8, self.size*0.3)  # Left side
        hull_path.lineTo(-self.size*0.6, -self.size*0.3) # Left upper hull
        hull_path.closeSubpath()
        
        # Hull gradient
        hull_gradient = QLinearGradient(0, -self.size*1.2, 0, self.size*0.8)
        hull_gradient.setColorAt(0, QColor(100, 150, 255))  # Light blue front
        hull_gradient.setColorAt(0.3, QColor(50, 100, 200)) # Medium blue
        hull_gradient.setColorAt(0.7, QColor(30, 70, 150))  # Dark blue
        hull_gradient.setColorAt(1, QColor(20, 50, 100))    # Very dark rear
        painter.setBrush(hull_gradient)
        painter.setPen(QPen(QColor(150, 200, 255), 2))
        painter.drawPath(hull_path)
        
        # Draw cockpit window
        cockpit_gradient = QRadialGradient(0, -self.size*0.5, self.size*0.4)
        cockpit_gradient.setColorAt(0, QColor(200, 230, 255, 150))  # Light center
        cockpit_gradient.setColorAt(0.7, QColor(100, 150, 255, 100)) # Medium edge
        cockpit_gradient.setColorAt(1, QColor(50, 100, 200, 50))     # Dark edge
        painter.setBrush(cockpit_gradient)
        painter.setPen(QPen(QColor(180, 220, 255), 1))
        painter.drawEllipse(QRectF(-self.size*0.3, -self.size*0.8, self.size*0.6, self.size*0.6))
        
        # Draw wing details/panels
        # Left wing panel
        painter.setBrush(QColor(80, 120, 180, 100))
        painter.setPen(QPen(QColor(120, 160, 220), 1))
        painter.drawRect(QRectF(-self.size*0.7, -self.size*0.1, self.size*0.3, self.size*0.4))
        
        # Right wing panel
        painter.drawRect(QRectF(self.size*0.4, -self.size*0.1, self.size*0.3, self.size*0.4))
        
        # Draw engine exhausts
        exhaust_gradient = QRadialGradient(0, self.size*0.7, self.size*0.4)
        exhaust_gradient.setColorAt(0, QColor(0, 200, 255, 200))  # Bright blue center
        exhaust_gradient.setColorAt(0.6, QColor(0, 150, 255, 150)) # Blue middle
        exhaust_gradient.setColorAt(1, QColor(0, 100, 200, 0))     # Transparent edge
        painter.setBrush(exhaust_gradient)
        painter.setPen(Qt.NoPen)
        
        # Left engine
        painter.drawEllipse(QRectF(-self.size*0.3, self.size*0.5, self.size*0.2, self.size*0.4))
        # Right engine
        painter.drawEllipse(QRectF(self.size*0.1, self.size*0.5, self.size*0.2, self.size*0.4))
        
        painter.restore()
        
        for bullet in self.bullets:
            bullet.draw(painter)

    def shoot(self, target_x, target_y, target_word, target_enemy=None):
        dx = target_x - self.x
        dy = target_y - self.y
        distance = math.sqrt(dx*dx + dy*dy)
        
        if distance > 0:
            # Tăng tốc độ đạn bằng cách normalize và nhân với hệ số cao hơn
            speed_multiplier = 1.5  # Tăng tốc độ đạn lên 50%
            dx = (dx/distance) * speed_multiplier
            dy = (dy/distance) * speed_multiplier
            
            if len(target_word) == 0:
                current_bullet_target = ""
            else:
                current_bullet_target = target_word
                
            bullet = Bullet(self.x, self.y - self.size/2, dx, dy, current_bullet_target, target_enemy)
            self.bullets.append(bullet)

class Bullet:
    def __init__(self, x, y, dx, dy, target_word, target_enemy=None):
        self.x = x
        self.y = y
        self.dx = dx
        self.dy = dy
        self.target_word = target_word
        self.target_enemy = target_enemy  # Tham chiếu đến kẻ địch mục tiêu
        self.speed = 40  # Tăng từ 30 lên 40 để bắn nhanh hơn nữa
        self.size = 5
        self.exploding = False
        self.explosion_frame = 0
        self.trail_positions = []
        
    def update(self):
        if not self.exploding:
            self.trail_positions.insert(0, (self.x, self.y))
            if len(self.trail_positions) > 1:  # Giảm từ 3 xuống 1 để trail cực ngắn
                self.trail_positions.pop()
            
            self.x += self.dx * self.speed
            self.y += self.dy * self.speed
        else:
            # Cập nhật vụ nổ
            self.explosion_frame += 1
        
    def draw(self, painter):
        if self.exploding:
            self.draw_explosion(painter)
            return

        painter.save()
        
        # Draw energy trail with plasma effect
        for i, (trail_x, trail_y) in enumerate(self.trail_positions):
            trail_opacity = 0.9 * (1 - i/len(self.trail_positions))
            trail_size = self.size * (1.0 - i * 0.1)
            
            painter.setOpacity(trail_opacity)
            
            # Plasma trail effect
            plasma_glow = QRadialGradient(trail_x, trail_y, trail_size * 2)
            plasma_glow.setColorAt(0, QColor(0, 255, 255, 200))    # Cyan center
            plasma_glow.setColorAt(0.3, QColor(0, 200, 255, 150))  # Blue middle
            plasma_glow.setColorAt(0.6, QColor(0, 150, 255, 100))  # Darker blue
            plasma_glow.setColorAt(1, QColor(0, 0, 0, 0))          # Transparent edge
            painter.setBrush(plasma_glow)
            painter.setPen(Qt.NoPen)
            painter.drawEllipse(QRectF(trail_x - trail_size, trail_y - trail_size,
                                     trail_size*2, trail_size*2))

        painter.setOpacity(1.0)
        
        # Draw main bullet core - energy plasma design
        core_radius = self.size * 1.8
        
        # Outer energy field
        outer_glow = QRadialGradient(self.x, self.y, core_radius)
        outer_glow.setColorAt(0, QColor(255, 255, 255, 100))    # White hot center
        outer_glow.setColorAt(0.2, QColor(0, 255, 255, 180))    # Cyan bright
        outer_glow.setColorAt(0.5, QColor(0, 200, 255, 120))    # Blue medium
        outer_glow.setColorAt(0.8, QColor(0, 100, 200, 60))     # Dark blue
        outer_glow.setColorAt(1, QColor(0, 0, 0, 0))            # Transparent
        painter.setBrush(outer_glow)
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(QRectF(self.x - core_radius, self.y - core_radius,
                                 core_radius*2, core_radius*2))
        
        # Middle energy ring
        middle_radius = self.size * 1.2
        middle_glow = QRadialGradient(self.x, self.y, middle_radius)
        middle_glow.setColorAt(0, QColor(255, 255, 255, 200))   # White core
        middle_glow.setColorAt(0.3, QColor(100, 255, 255, 180)) # Light cyan
        middle_glow.setColorAt(0.7, QColor(0, 200, 255, 120))   # Blue
        middle_glow.setColorAt(1, QColor(0, 0, 0, 0))           # Transparent
        painter.setBrush(middle_glow)
        painter.drawEllipse(QRectF(self.x - middle_radius, self.y - middle_radius,
                                 middle_radius*2, middle_radius*2))
        
        # Inner core - pure energy
        inner_radius = self.size * 0.8
        inner_glow = QRadialGradient(self.x, self.y, inner_radius)
        inner_glow.setColorAt(0, QColor(255, 255, 255, 255))    # Pure white center
        inner_glow.setColorAt(0.4, QColor(200, 255, 255, 200))  # Light cyan
        inner_glow.setColorAt(0.8, QColor(100, 200, 255, 100))  # Cyan edge
        inner_glow.setColorAt(1, QColor(0, 0, 0, 0))            # Transparent
        painter.setBrush(inner_glow)
        painter.drawEllipse(QRectF(self.x - inner_radius, self.y - inner_radius,
                                 inner_radius*2, inner_radius*2))
        
        # Central bright core
        core_size = self.size * 0.4
        painter.setBrush(QBrush(QColor(255, 255, 255, 255)))
        painter.setPen(QPen(QColor(200, 255, 255), 1))
        painter.drawEllipse(QRectF(self.x - core_size, self.y - core_size,
                                 core_size*2, core_size*2))
        
        # Energy crackles around bullet
        painter.setPen(QPen(QColor(150, 255, 255, 180), 2))
        crackle_length = self.size * 0.6
        for angle in [0, math.pi/2, math.pi, 3*math.pi/2]:
            start_x = self.x + math.cos(angle) * self.size * 0.5
            start_y = self.y + math.sin(angle) * self.size * 0.5
            end_x = self.x + math.cos(angle) * crackle_length
            end_y = self.y + math.sin(angle) * crackle_length
            painter.drawLine(int(start_x), int(start_y), int(end_x), int(end_y))
        
        painter.restore()
        
        painter.setOpacity(1.0)
        glow = QRadialGradient(self.x, self.y, self.size * 2.5)
        glow.setColorAt(0, QColor(255, 255, 0))
        glow.setColorAt(0.3, QColor(255, 200, 0))
        glow.setColorAt(0.6, QColor(255, 100, 0, 150))
        glow.setColorAt(1, QColor(0, 0, 0, 0))
        painter.setBrush(glow)
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(QRectF(self.x - self.size*3, self.y - self.size*3,
                                 self.size*6, self.size*6))
        
        painter.setBrush(QBrush(QColor(255, 255, 0)))
        painter.setPen(QPen(QColor(255, 200, 0), 1))
        painter.drawEllipse(QRectF(self.x - self.size, self.y - self.size,
                                 self.size*2, self.size*2))
        
        painter.restore()

    def draw_explosion(self, painter):
        painter.save()
        painter.translate(self.x, self.y)
        
        # Energy discharge explosion
        progress = min(1.0, self.explosion_frame / 25.0)  # Slightly longer explosion
        base_size = self.size * (1 + progress * 3)
        opacity = 1.0 - progress**0.8  # Non-linear fade for better effect
        painter.setOpacity(opacity)
        
        # Outer energy burst
        outer_glow = QRadialGradient(0, 0, base_size * 2)
        outer_glow.setColorAt(0, QColor(255, 255, 255, int(200 * opacity)))  # White center
        outer_glow.setColorAt(0.2, QColor(100, 255, 255, int(180 * opacity))) # Cyan
        outer_glow.setColorAt(0.5, QColor(0, 200, 255, int(120 * opacity)))   # Blue
        outer_glow.setColorAt(0.8, QColor(0, 100, 200, int(60 * opacity)))    # Dark blue
        outer_glow.setColorAt(1, QColor(0, 0, 0, 0))                          # Transparent
        painter.setBrush(outer_glow)
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(QRectF(-base_size*2, -base_size*2, base_size*4, base_size*4))
        
        # Inner energy core
        inner_glow = QRadialGradient(0, 0, base_size)
        inner_glow.setColorAt(0, QColor(255, 255, 255, int(255 * opacity)))   # Pure white
        inner_glow.setColorAt(0.3, QColor(200, 255, 255, int(200 * opacity))) # Light cyan
        inner_glow.setColorAt(0.7, QColor(100, 200, 255, int(120 * opacity))) # Cyan blue
        inner_glow.setColorAt(1, QColor(0, 0, 0, 0))                          # Transparent
        painter.setBrush(inner_glow)
        painter.drawEllipse(QRectF(-base_size, -base_size, base_size*2, base_size*2))
        
        # Energy sparks radiating outward
        if progress < 0.7:
            painter.setPen(QPen(QColor(255, 255, 255, int(180 * (1-progress))), 2))
            spark_count = 6
            for i in range(spark_count):
                angle = (i / spark_count) * 2 * math.pi
                spark_length = progress * base_size * 1.5
                end_x = math.cos(angle) * spark_length
                end_y = math.sin(angle) * spark_length
                painter.drawLine(0, 0, int(end_x), int(end_y))
        
        painter.restore()


class BossShip(SpaceShip):
    """Lớp phi thuyền Boss - lớn hơn và mạnh hơn"""
    def __init__(self, x, y, word="", color=Qt.red, hp=5):
        super().__init__(x, y, word, color)
        self.width = 120  # Lớn hơn SpaceShip thông thường (80)
        self.height = 80  # Lớn hơn SpaceShip thông thường (60) 
        self.size = 60   # Tăng size từ 30 lên 60 để boss lớn hơn rất nhiều
        self.speed = 2.8  # Tăng từ 2.0 lên 2.8
        self.hp = hp  # Boss HP được truyền từ bên ngoài
        self.max_hp = hp
        self.is_boss = True
        
    def draw(self, painter):
        """Vẽ Boss Ship - thiết kế Dreadnought/Mothership đe dọa"""
        if self.destroyed:
            return

        if self.exploding:
            self.draw_explosion(painter)
            return

        painter.save()
        painter.translate(self.x, self.y)

        # Draw massive ominous aura around boss
        boss_aura = QRadialGradient(0, 0, self.size * 3.5)
        boss_aura.setColorAt(0, QColor(150, 0, 0, 60))     # Dark red center
        boss_aura.setColorAt(0.3, QColor(200, 0, 0, 40))   # Red middle
        boss_aura.setColorAt(0.6, QColor(255, 50, 0, 20))  # Orange outer
        boss_aura.setColorAt(1, QColor(0, 0, 0, 0))        # Transparent edge
        painter.setBrush(boss_aura)
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(QRectF(-self.size*3.5, -self.size*3.5, self.size*7, self.size*7))

        # Draw main command section (center large hull)
        command_hull = QPainterPath()
        command_hull.moveTo(0, -self.size*2.0)              # Top point
        command_hull.lineTo(self.size*1.8, -self.size*1.2)  # Right upper
        command_hull.lineTo(self.size*2.2, 0)               # Right middle peak
        command_hull.lineTo(self.size*1.8, self.size*1.2)   # Right lower
        command_hull.lineTo(0, self.size*1.8)               # Bottom point
        command_hull.lineTo(-self.size*1.8, self.size*1.2)  # Left lower
        command_hull.lineTo(-self.size*2.2, 0)              # Left middle peak
        command_hull.lineTo(-self.size*1.8, -self.size*1.2) # Left upper
        command_hull.closeSubpath()
        
        # Command hull gradient - dark intimidating
        command_gradient = QLinearGradient(0, -self.size*2.0, 0, self.size*1.8)
        command_gradient.setColorAt(0, QColor(80, 0, 0))     # Very dark red top
        command_gradient.setColorAt(0.2, QColor(120, 20, 20)) # Dark red
        command_gradient.setColorAt(0.5, QColor(100, 10, 10)) # Darker middle
        command_gradient.setColorAt(0.8, QColor(60, 0, 0))    # Very dark
        command_gradient.setColorAt(1, QColor(40, 0, 0))      # Almost black bottom
        painter.setBrush(command_gradient)
        painter.setPen(QPen(QColor(150, 30, 30), 3))
        painter.drawPath(command_hull)

        # Draw side weapon pods
        weapon_pod_gradient = QLinearGradient(0, -self.size*1.0, 0, self.size*1.0)
        weapon_pod_gradient.setColorAt(0, QColor(100, 15, 15))
        weapon_pod_gradient.setColorAt(0.5, QColor(80, 10, 10))
        weapon_pod_gradient.setColorAt(1, QColor(50, 5, 5))
        painter.setBrush(weapon_pod_gradient)
        painter.setPen(QPen(QColor(120, 20, 20), 2))
        
        # Left weapon pod
        left_pod = QPainterPath()
        left_pod.moveTo(-self.size*3.0, -self.size*0.8)
        left_pod.lineTo(-self.size*2.3, -self.size*1.2)
        left_pod.lineTo(-self.size*2.3, self.size*1.2)
        left_pod.lineTo(-self.size*3.0, self.size*0.8)
        left_pod.lineTo(-self.size*3.5, self.size*0.4)
        left_pod.lineTo(-self.size*3.5, -self.size*0.4)
        left_pod.closeSubpath()
        painter.drawPath(left_pod)
        
        # Right weapon pod
        right_pod = QPainterPath()
        right_pod.moveTo(self.size*3.0, -self.size*0.8)
        right_pod.lineTo(self.size*2.3, -self.size*1.2)
        right_pod.lineTo(self.size*2.3, self.size*1.2)
        right_pod.lineTo(self.size*3.0, self.size*0.8)
        right_pod.lineTo(self.size*3.5, self.size*0.4)
        right_pod.lineTo(self.size*3.5, -self.size*0.4)
        right_pod.closeSubpath()
        painter.drawPath(right_pod)

        # Draw heavy armor plating with rivets
        armor_color = QColor(60, 10, 10)
        painter.setBrush(armor_color)
        painter.setPen(QPen(QColor(100, 20, 20), 2))
        
        # Center armor sections
        painter.drawRect(QRectF(-self.size*0.8, -self.size*1.5, self.size*1.6, self.size*0.8))
        painter.drawRect(QRectF(-self.size*0.8, -self.size*0.4, self.size*1.6, self.size*0.8))
        painter.drawRect(QRectF(-self.size*0.8, self.size*0.6, self.size*1.6, self.size*0.8))
        
        # Side armor sections
        painter.drawRect(QRectF(-self.size*2.8, -self.size*0.6, self.size*0.6, self.size*1.2))
        painter.drawRect(QRectF(self.size*2.2, -self.size*0.6, self.size*0.6, self.size*1.2))

        # Draw massive weapon batteries
        cannon_gradient = QLinearGradient(0, -self.size*0.5, 0, self.size*0.5)
        cannon_gradient.setColorAt(0, QColor(40, 40, 40))
        cannon_gradient.setColorAt(0.5, QColor(80, 80, 80))
        cannon_gradient.setColorAt(1, QColor(30, 30, 30))
        painter.setBrush(cannon_gradient)
        painter.setPen(QPen(QColor(100, 100, 100), 2))
        
        # Main cannons
        painter.drawRect(QRectF(-self.size*3.3, -self.size*0.3, self.size*0.8, self.size*0.6))
        painter.drawRect(QRectF(self.size*2.5, -self.size*0.3, self.size*0.8, self.size*0.6))
        
        # Secondary cannons
        painter.drawRect(QRectF(-self.size*1.5, -self.size*1.8, self.size*0.4, self.size*0.8))
        painter.drawRect(QRectF(self.size*1.1, -self.size*1.8, self.size*0.4, self.size*0.8))
        painter.drawRect(QRectF(-self.size*1.5, self.size*1.0, self.size*0.4, self.size*0.8))
        painter.drawRect(QRectF(self.size*1.1, self.size*1.0, self.size*0.4, self.size*0.8))

        # Draw menacing command bridge with multiple eyes/sensors
        bridge_gradient = QRadialGradient(0, -self.size*1.2, self.size*0.8)
        bridge_gradient.setColorAt(0, QColor(100, 0, 0, 180))
        bridge_gradient.setColorAt(0.5, QColor(150, 0, 0, 140))
        bridge_gradient.setColorAt(1, QColor(80, 0, 0, 100))
        painter.setBrush(bridge_gradient)
        painter.setPen(QPen(QColor(200, 50, 50), 2))
        painter.drawEllipse(QRectF(-self.size*0.8, -self.size*1.6, self.size*1.6, self.size*0.8))

        # Draw multiple glowing red sensors/eyes
        eye_glow = QRadialGradient(0, 0, self.size*0.2)
        eye_glow.setColorAt(0, QColor(255, 0, 0, 255))
        eye_glow.setColorAt(0.5, QColor(255, 100, 100, 200))
        eye_glow.setColorAt(1, QColor(150, 0, 0, 0))
        painter.setBrush(eye_glow)
        painter.setPen(Qt.NoPen)
        
        # Main eyes
        painter.drawEllipse(QRectF(-self.size*0.5, -self.size*1.4, self.size*0.3, self.size*0.2))
        painter.drawEllipse(QRectF(self.size*0.2, -self.size*1.4, self.size*0.3, self.size*0.2))
        
        # Additional sensor arrays
        painter.drawEllipse(QRectF(-self.size*0.2, -self.size*1.2, self.size*0.15, self.size*0.1))
        painter.drawEllipse(QRectF(self.size*0.05, -self.size*1.2, self.size*0.15, self.size*0.1))

        # Draw engine exhausts with menacing red glow
        engine_gradient = QRadialGradient(0, self.size*1.5, self.size*0.8)
        engine_gradient.setColorAt(0, QColor(255, 0, 0, 220))    # Bright red center
        engine_gradient.setColorAt(0.4, QColor(255, 100, 0, 180)) # Orange middle
        engine_gradient.setColorAt(0.7, QColor(200, 0, 0, 120))   # Dark red
        engine_gradient.setColorAt(1, QColor(0, 0, 0, 0))        # Transparent
        painter.setBrush(engine_gradient)
        painter.setPen(Qt.NoPen)
        
        # Main engines
        painter.drawEllipse(QRectF(-self.size*0.6, self.size*1.2, self.size*0.4, self.size*0.8))
        painter.drawEllipse(QRectF(self.size*0.2, self.size*1.2, self.size*0.4, self.size*0.8))
        
        # Secondary thrusters
        painter.drawEllipse(QRectF(-self.size*2.6, self.size*0.6, self.size*0.3, self.size*0.6))
        painter.drawEllipse(QRectF(self.size*2.3, self.size*0.6, self.size*0.3, self.size*0.6))
        
        # Draw HP bar above boss
        if hasattr(self, 'hp') and hasattr(self, 'max_hp'):
            bar_width = self.size * 2.0
            bar_height = 8
            bar_y = -self.size * 2.2
            
            # Background bar
            painter.setBrush(QColor(100, 0, 0, 150))
            painter.setPen(QPen(QColor(150, 0, 0), 1))
            painter.drawRect(QRectF(-bar_width/2, bar_y, bar_width, bar_height))
            
            # HP bar
            hp_percentage = self.hp / self.max_hp
            hp_width = bar_width * hp_percentage
            hp_gradient = QLinearGradient(-bar_width/2, bar_y, -bar_width/2 + hp_width, bar_y)
            hp_gradient.setColorAt(0, QColor(255, 0, 0))
            hp_gradient.setColorAt(1, QColor(255, 100, 0))
            painter.setBrush(hp_gradient)
            painter.setPen(Qt.NoPen)
            painter.drawRect(QRectF(-bar_width/2, bar_y, hp_width, bar_height))
            
        painter.restore()
        
        # Vẽ từ với textbox lớn hơn cho boss
        if self.current_word:
            painter.setPen(QPen(QColor(255, 255, 100), 2))  # Màu vàng cho text boss
            painter.setFont(QFont("Arial", 16, QFont.Bold))  # Font lớn hơn
            
            # Tính toán kích thước text box cho từ dài
            full_text_rect = painter.fontMetrics().boundingRect(self.word)  # Toàn bộ từ gốc
            typed_text_rect = painter.fontMetrics().boundingRect(self.typed_word) if self.typed_word else painter.fontMetrics().boundingRect("")
            remaining_text_rect = painter.fontMetrics().boundingRect(self.current_word)
            
            text_width = max(full_text_rect.width() + 30, 180)  # Tối thiểu 180px width cho từ
            text_height = painter.fontMetrics().height() * 2 + 15  # Cao cho 2 hàng
            
            text_x = int(self.x - text_width // 2)
            text_y = int(self.y + self.size + 25)  # Gần boss hơn
            
            # Vẽ nền cho text box
            painter.setBrush(QColor(0, 0, 0, 180))  # Nền đậm hơn
            painter.setPen(QPen(QColor(255, 255, 100), 2))  # Viền vàng
            painter.drawRoundedRect(int(text_x), int(text_y - text_height), 
                                  int(text_width), int(text_height + 10), 5, 5)
            
            # Vẽ text đã gõ ở hàng trên (màu xanh lá)
            if self.typed_word:
                typed_draw_x = int(self.x - typed_text_rect.width() // 2)
                typed_draw_y = int(text_y - text_height + 18)  # Hàng trên
                painter.setPen(QPen(QColor(100, 255, 100), 2))
                painter.drawText(typed_draw_x, typed_draw_y, self.typed_word)
            
            # Vẽ text chưa gõ ở hàng dưới (màu vàng)
            remaining_draw_x = int(self.x - remaining_text_rect.width() // 2)
            remaining_draw_y = int(text_y - 3)  # Hàng dưới
            painter.setPen(QPen(QColor(255, 255, 100), 2))
            painter.drawText(remaining_draw_x, remaining_draw_y, self.current_word)
        
    def draw_explosion(self, painter):
        """Vụ nổ boss hoành tráng như supernova"""
        print(f"Boss đang nổ! Frame: {self.explosion_frame}")  # Debug
        painter.save()
        painter.translate(self.x, self.y)
        
        progress = min(1.0, self.explosion_frame / 120.0)  # Nổ rất lâu (120 frame)
        opacity = 1.0 - progress**0.5  # Fade out chậm hơn
        painter.setOpacity(opacity)
        
        # Shockwave outer ring - mở rộng nhanh
        shockwave_radius = self.size * (1 + progress * 8)
        shockwave_glow = QRadialGradient(0, 0, shockwave_radius)
        shockwave_glow.setColorAt(0, QColor(255, 255, 255, 0))
        shockwave_glow.setColorAt(0.85, QColor(255, 100, 0, int(180 * opacity)))
        shockwave_glow.setColorAt(0.95, QColor(255, 0, 0, int(255 * opacity)))
        shockwave_glow.setColorAt(1, QColor(150, 0, 0, 0))
        painter.setBrush(shockwave_glow)
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(QRectF(-shockwave_radius, -shockwave_radius, 
                                  shockwave_radius*2, shockwave_radius*2))
        
        # Main explosion core - multiple expanding rings
        for ring in range(5):
            ring_progress = max(0, progress - ring * 0.1)
            ring_size = self.size * (2 + ring_progress * (4 + ring))
            ring_opacity = opacity * (1 - ring * 0.15)
            
            if ring_opacity > 0:
                core_glow = QRadialGradient(0, 0, ring_size)
                if ring == 0:  # Center ring - white hot
                    core_glow.setColorAt(0, QColor(255, 255, 255, int(255 * ring_opacity)))
                    core_glow.setColorAt(0.3, QColor(255, 255, 200, int(200 * ring_opacity)))
                    core_glow.setColorAt(0.6, QColor(255, 200, 0, int(150 * ring_opacity)))
                elif ring == 1:  # Second ring - yellow
                    core_glow.setColorAt(0, QColor(255, 255, 0, int(220 * ring_opacity)))
                    core_glow.setColorAt(0.4, QColor(255, 150, 0, int(180 * ring_opacity)))
                    core_glow.setColorAt(0.7, QColor(255, 100, 0, int(120 * ring_opacity)))
                elif ring == 2:  # Third ring - orange
                    core_glow.setColorAt(0, QColor(255, 150, 0, int(200 * ring_opacity)))
                    core_glow.setColorAt(0.5, QColor(255, 100, 0, int(150 * ring_opacity)))
                    core_glow.setColorAt(0.8, QColor(255, 50, 0, int(100 * ring_opacity)))
                else:  # Outer rings - red
                    core_glow.setColorAt(0, QColor(255, 50, 0, int(180 * ring_opacity)))
                    core_glow.setColorAt(0.6, QColor(200, 0, 0, int(120 * ring_opacity)))
                    core_glow.setColorAt(0.9, QColor(100, 0, 0, int(60 * ring_opacity)))
                
                core_glow.setColorAt(1, QColor(0, 0, 0, 0))
                painter.setBrush(core_glow)
                painter.drawEllipse(QRectF(-ring_size, -ring_size, ring_size*2, ring_size*2))
        
        # Debris particles flying outward
        if progress < 0.8:
            debris_count = 12
            for i in range(debris_count):
                angle = (i / debris_count) * 2 * math.pi
                distance = progress * self.size * (3 + i % 3)
                debris_x = math.cos(angle) * distance
                debris_y = math.sin(angle) * distance
                debris_size = self.size * (0.1 + (i % 3) * 0.05) * (1 - progress)
                
                debris_glow = QRadialGradient(debris_x, debris_y, debris_size * 2)
                debris_glow.setColorAt(0, QColor(255, 200, 0, int(200 * (1-progress))))
                debris_glow.setColorAt(0.5, QColor(255, 100, 0, int(150 * (1-progress))))
                debris_glow.setColorAt(1, QColor(0, 0, 0, 0))
                painter.setBrush(debris_glow)
                painter.drawEllipse(QRectF(debris_x - debris_size, debris_y - debris_size,
                                          debris_size*2, debris_size*2))
        
        # Lightning/energy arcs radiating outward
        if progress < 0.6:
            painter.setPen(QPen(QColor(255, 255, 255, int(255 * (1-progress) * 0.8)), 3))
            arc_count = 8
            for i in range(arc_count):
                angle = (i / arc_count) * 2 * math.pi
                arc_length = progress * self.size * 4
                end_x = math.cos(angle) * arc_length
                end_y = math.sin(angle) * arc_length
                
                # Add some random variation to arc endpoints
                end_x += (i % 3 - 1) * self.size * 0.3
                end_y += ((i + 1) % 3 - 1) * self.size * 0.3
                
                painter.drawLine(0, 0, int(end_x), int(end_y))
        
        self.explosion_frame += 1
        if self.explosion_frame >= 120:  # Nổ rất lâu
            self.destroyed = True
            
        painter.restore()

    def take_damage(self):
        """Boss nhận damage"""
        self.hp -= 1
        return self.hp <= 0  # Trả về True nếu boss chết
