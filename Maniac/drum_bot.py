import pyautogui
from pynput.keyboard import Key, Controller
import time
import threading
import numpy as np
import cv2
import ctypes
import psutil
import os

#816 901
#912 901
#1012 901
#1105 901
user32 = ctypes.windll.user32
white = (200,200,200)
# Virtual key codes
VK_D = 0x44
VK_F = 0x46
VK_J = 0x4A
VK_K = 0x4B

def press_key(vk_code):
    """Direct Windows key press - fastest method"""
    user32.keybd_event(vk_code, 0, 0, 0)  # Key down

def release_key(vk_code):
    user32.keybd_event(vk_code, 0, 2, 0)  # Key up
    

dPress = False
fPress = False
jPress = False
kPress = False

p = psutil.Process(os.getpid())
p.nice(psutil.HIGH_PRIORITY_CLASS)

delay = 0.1
REGION = (600, 720, 700,50)

ss = pyautogui.screenshot(region=REGION)
#540 820
keyboard = Controller()

def check_d(ss):
    global dPress
    for i in range(20, 49):
        pixel1 = ss.getpixel((260,i))
        if(pixel1 >= white):
            press_key(VK_D)
            dPress = True
            break
        elif(dPress == True):
            release_key(VK_D)
            dPress = False
            break


def check_f(ss):
    global fPress
    for i in range(20, 49):
        pixel2 = ss.getpixel((330,i))
        if(pixel2 >= white):
            press_key(VK_F)
            fPress = True
            break
        elif(fPress == True):
            release_key(VK_F)
            fPress = False
            break


def check_j(ss):
    global jPress
    for i in range(20, 49):
        pixel3 = ss.getpixel((400,i))
        if(pixel3 >= white):
            press_key(VK_J)
            jPress = True
            break
        elif(jPress == True):
            release_key(VK_J)
            jPress = False
            break


def check_k(ss):
    global kPress
    for i in range(20, 49):
        pixel4 = ss.getpixel((467,i))
        if(pixel4 >= white):
            press_key(VK_K)
            kPress = True
            break
        elif(kPress == True):
            release_key(VK_K)
            kPress = False
            break


def create_ss():
    global ss
    ss = pyautogui.screenshot(region=REGION)
    check_d(ss)
    check_f(ss)
    check_j(ss)
    check_k(ss)

while True:
    create_ss()
    





    
    
    










