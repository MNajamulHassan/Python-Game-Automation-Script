import time
import pydirectinput
import pyautogui

def click(x, y, delay=0.2, count=1):
    pydirectinput.moveTo(x, y)
    time.sleep(delay)
    pydirectinput.moveTo(x+1, y+1)
    for _ in range(count):
        pydirectinput.click()

def scan_for_color(target_hex, step=15):
    target = tuple(int(target_hex[i:i+2], 16) for i in (0, 2, 4))  # hex -> rgb
    screenshot = pyautogui.screenshot()  # capture once, save to variable
    width, height = screenshot.size     # get dimensions from the image object

    for x in range(0, width, step):
        for y in range(0, height, step):
            if screenshot.getpixel((x, y)) == target:  # use the saved image
                return x, y
    return None