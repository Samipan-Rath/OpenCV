import cv2

image=cv2.imread("filtering & blurring/nature image cv2.jpg")

blurred=cv2.GaussianBlur(image,(7,7),0)

cv2.imshow("original image",image)
cv2.imshow("blurred image",blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()


