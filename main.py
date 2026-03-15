import pyautogui
import time

print("Turn on the game, program is starting...")
time.sleep(3)

# remove delay between pyautogui actions
pyautogui.PAUSE = 0

while True:
    # take screenshot of the game area
    img = pyautogui.screenshot(region=(70, 500, 400, 320))
    pixels = img.load()

    # detect background color
    bg_r, bg_g, bg_b = pixels[300, 40]

    jump = False

    # scan area in front of the T. rex
    for x in range(250, 370):

        if jump:
            break

        for y in range(170, 235):

            r, g, b = pixels[x, y]

            # if pixel is different from background -> obstacle detected
            if abs(r - bg_r) > 40 or abs(g - bg_g) > 40 or abs(b - bg_b) > 40:
                pyautogui.press("space")
                jump = True
                time.sleep(0.2)
                break
