import cv2

image=cv2.imread("image resizing and shaping\samipan.jpg")

if image is not None:
    cropped=image[100:200,50:150]
    cv2.imshow("originak image",image)
    cv2.imshow("cropped",cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()