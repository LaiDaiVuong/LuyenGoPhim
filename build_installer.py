import PyInstaller.__main__
import os

# Get the current directory
current_dir = os.path.dirname(os.path.abspath(__file__))

# Prepare the arguments list
args = [
    'main.py',
    '--name=LuyenGoPhim',
    '--onefile',
    '--windowed',
    '--add-data=data;data',
    '--hidden-import=PyQt5',
    '--hidden-import=PyQt5.QtCore',
    '--hidden-import=PyQt5.QtGui',
    '--hidden-import=PyQt5.QtWidgets',
    '--clean',
    '--noconsole',
]

# Add icon if it exists
if os.path.exists('icon.ico'):
    args.append('--icon=icon.ico')
elif os.path.exists('data/app_icon.ico'):
    args.append('--icon=data/app_icon.ico')

# Add sounds folder to data
if os.path.exists('sounds'):
    args.append('--add-data=sounds;sounds')

print("Building LuyenGoPhim with PyInstaller...")
print("Arguments:", args)

# Run PyInstaller
PyInstaller.__main__.run(args)