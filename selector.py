# selector.py
import cv2
import pyautogui
import numpy as np
from time import sleep

def select_region(window_scale=1.0):
    """
    Lets the user select a region on a screenshot.
    
    Args:
        window_scale (float): scale factor for the preview window (for easier selection)
    
    Returns:
        tuple: (x, y, width, height) of selected region
    """
    # Take a full screenshot
    img = pyautogui.screenshot()
    img = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)

    # Resize for easier selection if scale != 1
    original_size = img.shape[:2]  # height, width
    if window_scale != 1.0:
        new_width = int(img.shape[1] * window_scale)
        new_height = int(img.shape[0] * window_scale)
        img_scaled = cv2.resize(img, (new_width, new_height))
    else:
        img_scaled = img.copy()

    # Let user select ROI
    roi = cv2.selectROI("Select Region", img_scaled, fromCenter=False, showCrosshair=True)
    cv2.destroyAllWindows()

    # Scale ROI back to original coordinates if needed
    if window_scale != 1.0:
        x = int(roi[0] / window_scale)
        y = int(roi[1] / window_scale)
        w = int(roi[2] / window_scale)
        h = int(roi[3] / window_scale)
    else:
        x, y, w, h = roi

    # Print coordinates
    print("Selected region coordinates:")
    print(f"  Top-left: ({x}, {y})")
    print(f"  Bottom-right: ({x+w}, {y+h})")
    print(f"  Width: {w}")
    print(f"  Height: {h}")

    return x, y, w, h

if __name__ == "__main__":
    sleep(2)
    region = select_region()  # smaller preview for easier selection
    print("Region selected:", region)