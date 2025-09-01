import pyautogui
import numpy as np
import cv2
import time
REGION = (600, 720, 700, 50)
time.sleep(5)
ss = pyautogui.screenshot(region=REGION)


ss.save(r"C:\Users\Iuli\Desktop\Maniac\ss.png")