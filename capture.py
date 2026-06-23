import cv2
import os
from datetime import datetime

os.makedirs("hasil/gambar", exist_ok=True)
os.makedirs("hasil/roi", exist_ok=True)


def simpan_hasil(frame, roi):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    file_gambar = f"hasil/gambar/ikan_{timestamp}.jpg"
    file_roi = f"hasil/roi/roi_{timestamp}.jpg"

    cv2.imwrite(file_gambar, frame)
    cv2.imwrite(file_roi, roi)

    return file_gambar, file_roi