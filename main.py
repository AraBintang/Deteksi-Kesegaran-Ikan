import cv2

from capture import simpan_hasil
from freshness import cek_kesegaran


# URL IP Webcam HP
url = "http://192.168.1.4:8080/video"

cap = cv2.VideoCapture(url)

if not cap.isOpened():
    print("Gagal terhubung ke kamera HP")
    exit()

cv2.namedWindow(
    "Deteksi Kesegaran Ikan",
    cv2.WINDOW_NORMAL
)

cv2.resizeWindow(
    "Deteksi Kesegaran Ikan",
    900,
    600
)

hasil_terakhir = None

while True:

    ret, frame = cap.read()

    if not ret:
        print("Kamera tidak terhubung")
        break

    h, w = frame.shape[:2]

    # Area ROI
    x1 = int(w * 0.35)
    y1 = int(h * 0.30)

    x2 = int(w * 0.65)
    y2 = int(h * 0.70)

    roi = frame[y1:y2, x1:x2]

    cv2.rectangle(
        frame,
        (x1, y1),
        (x2, y2),
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        "Posisikan INSANG pada kotak hijau",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.putText(
        frame,
        "SPACE = Scan | Q = Keluar",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    if hasil_terakhir:

        cv2.putText(
            frame,
            f"Status : {hasil_terakhir['status']}",
            (20, 130),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.9,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"Red : {hasil_terakhir['red']}",
            (20, 170),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 255),
            2
        )

    cv2.imshow(
        "Deteksi Kesegaran Ikan",
        frame
    )

    key = cv2.waitKey(1) & 0xFF

    # SPACE
    if key == 32:

        hasil_terakhir = cek_kesegaran(roi)

        gambar, roi_file = simpan_hasil(
            frame,
            roi
        )

        print("=" * 40)
        print("HASIL ANALISIS")
        print("=" * 40)
        print("Status :", hasil_terakhir["status"])
        print("Red    :", hasil_terakhir["red"])
        print("Green  :", hasil_terakhir["green"])
        print("Blue   :", hasil_terakhir["blue"])
        print("Hue    :", hasil_terakhir["hue"])
        print("Sat    :", hasil_terakhir["saturation"])
        print("Value  :", hasil_terakhir["value"])
        print("=" * 40)

        print("Gambar :", gambar)
        print("ROI    :", roi_file)

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()