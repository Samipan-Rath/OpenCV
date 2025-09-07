import cv2
image=cv2.imread("image drawing function\samipan.jpg")

if image is None:
    print("Oops! your image is not working")

else:
    print("image loaded successfully")

    pt1=(500,100)
    pt2=(400,500)
    color=(0,256,256)
    thickness=5

    cv2.rectangle(image,pt1,pt2,color,thickness)

    cv2.imshow("image focusing rectangle",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()