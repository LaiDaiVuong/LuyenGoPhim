import sys
import time
sys.path.append('c:/Users/vuong/OneDrive/Desktop/LuyenGoPhim')
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QKeyEvent
import jump_typing_game

app = QApplication([])

# Helper to send characters

def send_text(game, text):
    ev = QKeyEvent(QKeyEvent.KeyPress, 0, Qt.NoModifier, text)
    game.keyPressEvent(ev)

# Start game with deterministic platform words

game = jump_typing_game.JumpTypingGame()

# Set a deterministic list of words to test
# We'll create a single platform with a known word

game.start_game()
# Replace platforms to avoid spawn

game.platforms = []
base = jump_typing_game.Platform("", game.screen_width // 2 - 125, game.screen_height - 60, 0)
base.last_standing_time = time.time()
game.platforms.append(base)

target_word = "abc"
platform = jump_typing_game.Platform(target_word, 100, -50, game.platform_fall_speed)
game.platforms.append(platform)

# Test 1: type one by one
send_text(game, 'a')
assert platform.typed_chars == 1, f"Expected 1 typed, got {platform.typed_chars}"
send_text(game, 'b')
assert platform.typed_chars == 2, f"Expected 2 typed, got {platform.typed_chars}"
send_text(game, 'c')
assert platform.completed, "Platform should be completed after typing 'abc'"

# Reset for multi-char test
platform.typed_chars = 0
platform.completed = False

# Test 2: paste full word
send_text(game, 'abc')
assert platform.completed, "Platform should be completed after pasting 'abc'"

# Reset for uppercase test
platform.typed_chars = 0
platform.completed = False

# Test 3: uppercase input
send_text(game, 'A')
assert platform.typed_chars == 1, f"Uppercase 'A' should be accepted as 'a'"

# Reset for wrong char behavior
platform.typed_chars = 0
platform.completed = False

# Test 4: wrong char
send_text(game, 'x')
assert platform.typed_chars == 0, "Wrong character should not increase typed_chars"

# Test 5: after wrong char, correct char should be accepted
send_text(game, 'a')
assert platform.typed_chars == 1, "After wrong attempt, correct character should still be accepted"

# Test 6: when multiple platforms, choose the bottom-most
game.platforms = [base]
lower_platform = jump_typing_game.Platform('zz', 100, 100, game.platform_fall_speed)
higher_platform = jump_typing_game.Platform('aa', 120, 50, game.platform_fall_speed)
game.platforms.append(lower_platform)
game.platforms.append(higher_platform)

# If we type 'a', it should apply to the bottom-most platform that has 'a' as next char (higher one is above but bottom-most is chosen)
send_text(game, 'a')
assert lower_platform.typed_chars == 0 and higher_platform.typed_chars == 1, "Bottom-most platform selection logic failed"

print('All typing logic tests passed')
app.quit()
