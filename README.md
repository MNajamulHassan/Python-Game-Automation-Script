# 🖱️ Pixel-Precise Game Automation (Python)

**Automate repetitive, timing-heavy game tasks by reading the screen.** The script finds targets by **pixel colour**, clicks them with DirectInput-compatible mouse events, and runs configurable action sequences until you press **F1**.

<p align="center">
  <img alt="Python 3.10+" src="https://img.shields.io/badge/python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white&labelColor=111827">
  &nbsp;
  <img alt="Windows" src="https://img.shields.io/badge/platform-Windows-3776AB?style=for-the-badge&logo=windows&logoColor=white&labelColor=111827">
  &nbsp;
  <img alt="Computer vision" src="https://img.shields.io/badge/vision-pixel%20colour%20matching-FFD43B?style=for-the-badge&labelColor=111827">
</p>

## How it works

```mermaid
flowchart LR
  S[Screenshot<br/>pyautogui] --> F{Scan grid<br/>every 15 px}
  F -->|colour match| C[Click target<br/>pydirectinput]
  F -->|none| W[Wait / next step]
  C --> Q[Action sequence<br/>train · farm · rebirth · upgrade]
  W --> Q
  Q --> K{F1 pressed?}
  K -->|no| S
  K -->|yes| X[Stop]
```

| Module | What's in it |
|---|---|
| `utils.py` | A reusable toolkit: click/double-click/keys, screenshots, `scan_for_color` (with a colour tolerance), region scans, `pixel_matches`, `dominant_color_in_region`, `wait_for_color` / `wait_for_color_gone` |
| `Utilities.py` | A minimal click + colour-scan pair used by the example script |
| `Kick_a_lucky_block.py` | An example bot: a configurable coordinate map and an action loop with an F1 kill switch |

## Run it

```bash
pip install -r requirements.txt
python Kick_a_lucky_block.py      # switch to the game window, press F1 to stop
```

Edit `coords` and `Target_hex` at the top of the script for your screen resolution and target colour.

> **Use responsibly.** Automation can break a game's terms of service. Only use it where that's allowed, for example in single-player games or for accessibility.
