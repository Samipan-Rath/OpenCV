import cv2

image=cv2.imread("phase 1\samipan.jpg")

if image is not None:
    cv2.imshow("samipan image",image)#open the window
    cv2.waitKey(0)#wait for a key
    cv2.destroyAllWindows()#close the window
else:
    print("could not load the image")