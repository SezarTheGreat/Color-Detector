import cv2
import numpy as np
from util import get_limits

yellow = [0, 255, 255]  # yellow in BGR
cap = cv2.VideoCapture(0)  # use default camera (0) or change as needed

if not cap.isOpened():
    print("Error: cannot open camera")
    exit(1)

while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        print("Warning: failed to read frame")
        break

    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lowerLimit, upperLimit = get_limits(color=yellow)
    mask = cv2.inRange(hsvImage, lowerLimit, upperLimit)

    # faster and safer bbox using numpy
    ys, xs = np.where(mask)
    if ys.size:
        x1, y1, x2, y2 = int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 5)

    cv2.imshow('frame', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()