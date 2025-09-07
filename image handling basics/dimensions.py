import cv2

image=cv2.imread("phase 1\samipan.jpg")

if image is not None:
    h,w,c=image.shape
    print(f"image loaded:\nheight:{h}\nwidth:{w}\nchannels:{c}")
else:
    print("could not load image")