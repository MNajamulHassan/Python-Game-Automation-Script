import time
import pydirectinput
import pyautogui
from PIL import Image
import numpy as np


# ── Input ────────────────────────────────────────────────────────────────────

def click(x, y, delay=0.2, count=1):
    pydirectinput.moveTo(x, y)
    time.sleep(delay)
    pydirectinput.moveTo(x + 1, y + 1)
    for _ in range(count):
        pydirectinput.click()
    time.sleep(delay)


def double_click(x, y, delay=0.2):
    click(x, y, delay=delay, count=2)


def press_key(key, delay=0.1):
    pydirectinput.press(key)
    time.sleep(delay)


# ── Screenshot ───────────────────────────────────────────────────────────────

def take_screenshot() -> Image.Image:
    """Capture the full screen and return a PIL Image (RGB)."""
    return pyautogui.screenshot().convert("RGB")


def get_pixel(img: Image.Image, x: int, y: int) -> tuple[int, int, int]:
    """Return the (R, G, B) of a pixel in a PIL image."""
    return img.getpixel((x, y))


def get_screen_size() -> tuple[int, int]:
    """Return (width, height) of the primary monitor."""
    return pyautogui.size()


# ── Color helpers ─────────────────────────────────────────────────────────────

def hex_to_rgb(hex_str: str) -> tuple[int, int, int]:
    """Convert a 6-char hex string (no #) to an (R, G, B) tuple."""
    hex_clean = hex_str.lstrip("#")
    return tuple(int(hex_clean[i:i+2], 16) for i in (0, 2, 4))


def color_distance(c1: tuple, c2: tuple) -> float:
    """Euclidean distance between two RGB tuples."""
    return sum((a - b) ** 2 for a, b in zip(c1, c2)) ** 0.5


def scan_for_color(target_hex: str, step: int = 15,
                   tolerance: int = 0) -> tuple[int, int] | None:
    """
    Scan the screen for a pixel that matches target_hex.
    If tolerance > 0, uses Euclidean distance instead of exact match.
    Returns (x, y) of the first match, or None.
    """
    target = hex_to_rgb(target_hex)
    screenshot = take_screenshot()
    width, height = screenshot.size
    for x in range(0, width, step):
        for y in range(0, height, step):
            pixel = screenshot.getpixel((x, y))
            if tolerance == 0:
                if pixel == target:
                    return x, y
            else:
                if color_distance(pixel, target) <= tolerance:
                    return x, y
    return None


def scan_region_for_color(target_hex: str, x1: int, y1: int,
                           x2: int, y2: int, step: int = 5,
                           tolerance: int = 20) -> tuple[int, int] | None:
    """
    Like scan_for_color but restricted to a bounding box (x1,y1)→(x2,y2).
    Useful for checking specific UI regions without scanning the whole screen.
    """
    target = hex_to_rgb(target_hex)
    screenshot = take_screenshot()
    for x in range(x1, x2, step):
        for y in range(y1, y2, step):
            pixel = screenshot.getpixel((x, y))
            if color_distance(pixel, target) <= tolerance:
                return x, y
    return None


def pixel_matches(x: int, y: int, target_hex: str,
                  tolerance: int = 30) -> bool:
    """Return True if the pixel at (x, y) is close to target_hex."""
    img = take_screenshot()
    pixel = get_pixel(img, x, y)
    return color_distance(pixel, hex_to_rgb(target_hex)) <= tolerance


def dominant_color_in_region(img: Image.Image,
                              x1: int, y1: int,
                              x2: int, y2: int) -> tuple[int, int, int]:
    """Return the mean RGB color of a rectangular region."""
    arr = np.array(img)[y1:y2, x1:x2]
    return tuple(arr.mean(axis=(0, 1)).astype(int))


# ── Wait helpers ──────────────────────────────────────────────────────────────

def wait_for_color(target_hex: str, x: int, y: int,
                   tolerance: int = 30, timeout: float = 10.0,
                   poll: float = 0.3) -> bool:
    """
    Block until pixel (x, y) matches target_hex, or timeout expires.
    Returns True if matched, False on timeout.
    """
    deadline = time.time() + timeout
    while time.time() < deadline:
        if pixel_matches(x, y, target_hex, tolerance):
            return True
        time.sleep(poll)
    return False


def wait_for_color_gone(target_hex: str, x: int, y: int,
                        tolerance: int = 30, timeout: float = 10.0,
                        poll: float = 0.3) -> bool:
    """Block until the color at (x, y) is no longer target_hex."""
    deadline = time.time() + timeout
    while time.time() < deadline:
        if not pixel_matches(x, y, target_hex, tolerance):
            return True
        time.sleep(poll)
    return False


def wait_seconds(s: float):
    time.sleep(s)
