import cv2

image=cv2.imread("image resizing and shaping\samipan.jpg")

if image is None:
    print("image not found")
else:
    print("image loaded")

    resized=cv2.resize(image,(700,700))#width and height

    cv2.imshow("original image",image)
    cv2.imshow("resized image",resized)
    cv2.imwrite("resized_output.png",resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()