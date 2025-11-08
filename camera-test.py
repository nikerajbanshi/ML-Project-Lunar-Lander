import cv2

cap = cv2.VideoCapture(1)  # Change from 0 to 1, try 0 again if this doesn’t work

if not cap.isOpened():
    print("Camera not detected. Trying different index...")
    cap = cv2.VideoCapture(0)  # Try default camera

if not cap.isOpened():
    print("Still no camera detected. Check your settings.")
else:
    print("Camera is working. Opening window...")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame")
            break

        cv2.imshow("Camera Feed", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break  # Press 'q' to exit

cap.release()
cv2.destroyAllWindows()
