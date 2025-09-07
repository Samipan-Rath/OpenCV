import cv2
image=cv2.imread("image drawing function\samipan.jpg")

if image is None:
    print("Oops! your image is not working")

else:
    print("image loaded successfully")

    center=(150,150)
    color=(0,256,256)
    thickness=-1
    radius=50

    cv2.circle(image,center,radius,color,thickness)

    cv2.imshow("drawing circle",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()