import cv2
import numpy as np


def cek_kesegaran(roi):

    mean_bgr = np.mean(roi, axis=(0, 1))

    blue = mean_bgr[0]
    green = mean_bgr[1]
    red = mean_bgr[2]

    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

    mean_hsv = np.mean(hsv, axis=(0, 1))

    hue = mean_hsv[0]
    saturation = mean_hsv[1]
    value = mean_hsv[2]

    if red >= 170:
        status = "SEGAR"

    elif red >= 120:
        status = "KURANG SEGAR"

    else:
        status = "TIDAK SEGAR"

    return {
        "status": status,
        "red": round(red, 2),
        "green": round(green, 2),
        "blue": round(blue, 2),
        "hue": round(hue, 2),
        "saturation": round(saturation, 2),
        "value": round(value, 2)
    }