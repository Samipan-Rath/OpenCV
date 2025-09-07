import cv2

image=cv2.imread("phase 1\samipan.jpg")

if image is not None:
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    cv2.imshow("grayscale_image",gray)
    cv2.waitKey(0)
else:
    print("print not load the image")