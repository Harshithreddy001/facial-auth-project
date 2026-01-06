import cv2
import face_recognition

cap = cv2.VideoCapture(0)
print("Press 's' to save your face")

while True:
    ret, frame = cap.read()
    cv2.imshow("Register Face", frame)

    if cv2.waitKey(1) & 0xFF == ord('s'):
        cv2.imwrite("known_face.jpg", frame)
        break

cap.release()
cv2.destroyAllWindows()
print("Face registered successfully.")
