"""04.12.2026"""

from pyautogui import pixel, position
from keyboard import is_pressed as press
from time import sleep

def to_hex(channel):
    h = hex(channel)[2:]
    return (h if len(str(h)) != 1 else "0"+h).upper()

while True:
    try:
        if press("ctrl") and press("alt") and press("c"):
            x,y = position()
            pixel_rgb = pixel(x,y)
            print(F"RGB: {', '.join(str(x) for x in pixel_rgb)}")
            print(f"HEX: #{''.join((to_hex(pixel_rgb[0]),to_hex(pixel_rgb[1]),to_hex(pixel_rgb[-1])))}\n")
            sleep(0.25)
    except KeyboardInterrupt:
        print("Exited upon user request.")
