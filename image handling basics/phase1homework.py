import cv2

image_path = input("Enter the path of the image: ")

image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found! Please check the path.")
else:
    
    grayscale = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Original Image", image)
    cv2.imshow("Grayscale Image", grayscale)

    save_path = input("Enter the path (with filename and extension) to save grayscale image: ")
    cv2.imwrite(save_path, grayscale)
    print(f"Grayscale image saved at {save_path}")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
