import time

import keyboard
import mss
import numpy as np
from PIL import Image
import pytesseract
import pyautogui as py
import os
import keyboard as kb
def center_click(positional):
    x,y,w,h = positional
    print(x,y,w,h)
    centerx = x +w/2
    centery = y +h/2

    return centerx,centery

pos= py.locateOnScreen("test.png", confidence=0.5)
for key,value in pos._asdict().items():
    print(key,value)

posplane= py.locateOnScreen("aviao.png", confidence=0.5)
print(posplane,center_click(posplane))

if posplane is not None:
    py.rightClick(center_click(posplane))

# while not keyboard.is_pressed('e'):
#     time.sleep(0.1)
#     if keyboard.is_pressed('q'):
#         pos = py.position()
#         print(pos)
