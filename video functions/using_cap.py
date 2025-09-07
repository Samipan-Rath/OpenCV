import cv2

cap=cv2.VideoCapture(1)

while True:
    ret,frame=cap.read()  #ret=true/false frame=image
    
    if not ret:
        print("could not read frame")
        break;
    
    cv2.imshow("webcam feed",frame)

    if cv2.waitKey(1) & 0xFF ==ord('q'):#113==113 true
        print("quitting")
        break
cap.release()
cv2.destroyAllWindows()