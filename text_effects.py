from PyQt5.QtWidgets import QGraphicsEffect
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor, QPainter

class FireEffect(QGraphicsEffect):
    def __init__(self, intensity=0.5):
        super().__init__()
        self.intensity = intensity

    def draw(self, painter):
        if self.intensity <= 0:
            self.drawSource(painter)
            return

        source = self.sourcePixmap()
        pixmap = source[0]  # Lấy QPixmap từ tuple trả về
        
        if pixmap is None:
            self.drawSource(painter)
            return

        painter.save()
        painter.setOpacity(self.intensity)
        
        # Vẽ một lớp màu cam-đỏ lên trên văn bản
        color = QColor(255, 69, 0, int(100 * self.intensity))  # Màu đỏ cam với độ trong suốt
        painter.fillRect(pixmap.rect(), color)
        
        # Vẽ source pixmap
        painter.drawPixmap(0, 0, pixmap)
        painter.restore()

class LightningEffect(QGraphicsEffect):
    def __init__(self, intensity=0.5):
        super().__init__()
        self.intensity = intensity

    def draw(self, painter):
        if self.intensity <= 0:
            self.drawSource(painter)
            return

        source = self.sourcePixmap()
        pixmap = source[0]  # Lấy QPixmap từ tuple trả về
        
        if pixmap is None:
            self.drawSource(painter)
            return

        painter.save()
        painter.setOpacity(self.intensity)
        
        # Vẽ một lớp màu vàng-xanh lên trên văn bản
        color = QColor(255, 255, 0, int(100 * self.intensity))  # Màu vàng với độ trong suốt
        painter.fillRect(pixmap.rect(), color)
        
        # Vẽ source pixmap
        painter.drawPixmap(0, 0, pixmap)
        painter.restore()
