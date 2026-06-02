import time
import keyboard
import pydirectinput
from Utilities import click, scan_for_color

Target_hex = "7117AD"
coords = {
    "Kick_btn": (1280, 1108),
    "upgrade_btn": (1259, 850),
    "rebirth_menu": (122, 786),
    "rebirth_btn": (1242, 968),
    "close_btn": (1724, 413)
}

def kick():
    x, y = coords["Kick_btn"]
    click(x, y, 0)
    time.sleep(0.2)
    click(x, y, 0)

def farm(count=600):
    for _ in range(count):
        pos = scan_for_color(Target_hex)
        if pos:
            click(pos[0], pos[1], 0)
            time.sleep(0.1)

def rebirth():
    click(*coords["rebirth_menu"], 0.5)
    click(*coords["rebirth_btn"], 0.5)
    click(*coords["close_btn"], 0)

def upgrade():
    click(*coords["upgrade_btn"])

def train():
    pydirectinput.press('1')

def run():
    train()
    farm()
    train()
    rebirth()
    upgrade()

if __name__ == "__main__":
    print("Move to Roblox screen - Bot started")
    while True:
        if keyboard.is_pressed("f1"):
            print("Bot stopped")
            break
        kick()