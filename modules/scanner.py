import cv2
import os

# Ouverture de la webcam
cap = cv2.VideoCapture(0)

# Résolution demandée
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

if not cap.isOpened():
    print("Impossible d'ouvrir la webcam.")
    exit()

# Évite plusieurs captures si on garde la touche appuyée
capture_autorisee = True

print("=== Scanner A4 ===")
print("S : capturer")
print("Q : quitter")

while True:

    ret, frame = cap.read()
    if not ret:
        break

    h, w = frame.shape[:2]

    # Dimensions du cadre A4
    box_h = int(h * 0.85)
    box_w = int(box_h / 1.414)

    if box_w > w - 40:
        box_w = w - 40
        box_h = int(box_w * 1.414)

    x1 = (w - box_w) // 2
    y1 = (h - box_h) // 2
    x2 = x1 + box_w
    y2 = y1 + box_h

    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

    cv2.putText(
        frame,
        "S = Capture   Q = Quitter",
        (20, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    cv2.imshow("Scanner A4", frame)

    key = cv2.waitKeyEx(20)

    # Relâchement de la touche
    if key == -1:
        capture_autorisee = True

    # Capture
    if key in (ord("s"), ord("S")) and capture_autorisee:
        capture_autorisee = False

        image = frame[y1:y2, x1:x2]

        nom = os.path.expanduser("~/scanner_a4/scan.png")

        if cv2.imwrite(nom, image):
            print(f"Photo enregistrée : {nom}")
        else:
            print("Erreur d'enregistrement.")

    # Quitter
    if key in (ord("q"), ord("Q")):
        break

cap.release()
cv2.destroyAllWindows()

