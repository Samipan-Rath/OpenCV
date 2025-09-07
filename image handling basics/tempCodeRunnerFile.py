import cv2

image=cv2.imread("phase 1\samipan.jpg")

if image is not None:
    success=cv2.imwrite("output_python.png",image)
    if success:
        print("image saved successfully as output_python.png")
    else:
        print("failed to save an image")
else:
    print("error:could not load image")