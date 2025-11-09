import sys
import time
sys.path.append('c:/Users/vuong/OneDrive/Desktop/LuyenGoPhim')
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QKeyEvent
import jump_typing_game

app = QApplication([])

game = jump_typing_game.JumpTypingGame()
# Start game and set a deterministic word and positions
game.start_game()
print('Initial base y:', game.platforms[0].y)
print('Initial base speed:', game.platforms[0].speed)

# Find the first non-empty platform
target = next((p for p in game.platforms if p.word), None)
print('Target platform:', target.word if target else None)

# Simulate typing the word
for ch in target.word:
    ev = QKeyEvent(QKeyEvent.KeyPress, 0, Qt.NoModifier, ch)
    game.keyPressEvent(ev)

print('After typing, player on y:', game.player.y)
print('After typing, base last_standing_time:', game.platforms[0].last_standing_time)

# Run the game loop a few times
base_y_before = game.platforms[0].y
for i in range(20):
    game.game_loop()
    time.sleep(0.01)

base_y_after = game.platforms[0].y
print('Base y before:', base_y_before, 'after:', base_y_after)

app.quit()
