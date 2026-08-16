import cv2
import os
import sys

base_dir = os.path.dirname(os.path.abspath(__file__))

# Try local cascade first, then fall back to OpenCV packaged cascades
cascade_filename = "haarcascade_frontalface_default.xml"
local_cascade = os.path.join(base_dir, cascade_filename)
if os.path.exists(local_cascade):
    cascade_path = local_cascade
else:
    cascade_path = os.path.join(cv2.data.haarcascades, cascade_filename)

print(f"Using cascade file: {cascade_path}")

# Load Haar Cascade model
face_cascade = cv2.CascadeClassifier(cascade_path)
if face_cascade.empty():
    print("ERROR: Haar Cascade XML file not found or failed to load!")
    input("Press Enter to exit...")
    sys.exit(1)

print("Face cascade classifier loaded successfully.")

# Open webcam (use CAP_DSHOW on Windows to reduce delay/black frames)
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("ERROR: Could not open webcam!")
    input("Press Enter to exit...")
    sys.exit(1)

print("Camera started successfully! Press Q to exit.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("ERROR: Could not read camera frame.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv2.putText(
        frame,
        f"Faces: {len(faces)}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("AI Face Detection", frame)

    if cv2.waitKey(1) & 0xFF in (ord("q"), ord("Q")):
        break

cap.release()
cv2.destroyAllWindows()