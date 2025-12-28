import cv2
import numpy as np
import pyautogui
import time


def get_next_piece():
    img = pyautogui.screenshot()
    img = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

    x, y, w, h = 801, 249, 305, 576
    selected_img = img[y:y+h, x:x+w]

    b, g, r = cv2.split(selected_img)
    tol = 60

    red_mask = (r > 100) & (g < tol) & (b < tol)
    red_mask = red_mask.astype(np.uint8) * 255
    num_red = np.sum(red_mask > 0)

    yellow_mask = (r > 100) & (g > 100) & (b < tol)
    yellow_mask = yellow_mask.astype(np.uint8) * 255
    num_yellow = np.sum(yellow_mask > 0)

    purple_mask = (r > 100) & (g < tol) & (b > 100)
    purple_mask = purple_mask.astype(np.uint8) * 255
    num_purple = np.sum(purple_mask > 0)

    green_mask = (g > 100) & (r < tol) & (b < tol)
    green_mask = green_mask.astype(np.uint8) * 255
    num_green = np.sum(green_mask > 0)

    light_blue_mask = (b > 100) & (g > 100) & (r < tol)            
    light_blue_mask = light_blue_mask.astype(np.uint8) * 255
    num_light_blue = np.sum(light_blue_mask > 0)

    orange_mask = (r > 100) & (g > 50) & (b < tol)
    orange_mask = orange_mask.astype(np.uint8) * 255
    num_orange = np.sum(orange_mask > 0)
    print(num_red, num_green, num_light_blue, num_orange, num_purple, num_yellow)
    if(num_red > 900):
        return 'Z'
    if(num_green > 900):
        return 'S'
    if(num_light_blue > 900):
        return 'I'
    if(num_light_blue > 900):
        return 'J'
    if(num_yellow > 900):
        return 'O'
    if(num_orange > 900):
        return 'L'
    if(num_purple > 900):
        return 'T'
    
    return '?'

if __name__ == "__main__":
    while True:
        piece = get_next_piece()
        print("Next piece:", piece)
        time.sleep(0.7)