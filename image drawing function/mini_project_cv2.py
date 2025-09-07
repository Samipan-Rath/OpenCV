import cv2


image_path = input("Enter the path of the image: ")
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found!")
else:
    
    print("\nChoose what you want to draw on the image:")
    print("1 - Line")
    print("2 - Circle")
    print("3 - Rectangle")
    print("4 - Text")

    choice = int(input("Enter your choice (1-4): "))

    
    if choice == 1:
        print("\nDrawing a Line...")
        x1, y1 = map(int, input("Enter starting point (x1 y1): ").split())
        x2, y2 = map(int, input("Enter ending point (x2 y2): ").split())
        color = tuple(map(int, input("Enter BGR color (e.g., 255 0 0 for Blue): ").split()))
        thickness = int(input("Enter thickness of line: "))
        cv2.line(image, (x1, y1), (x2, y2), color, thickness)

    elif choice == 2:
        print("\nDrawing a Circle...")
        cx, cy = map(int, input("Enter center (x y): ").split())
        radius = int(input("Enter radius: "))
        color = tuple(map(int, input("Enter BGR color (e.g., 0 255 0 for Green): ").split()))
        thickness = int(input("Enter thickness (-1 for filled): "))
        cv2.circle(image, (cx, cy), radius, color, thickness)

    elif choice == 3:
        print("\nDrawing a Rectangle...")
        x1, y1 = map(int, input("Enter top-left corner (x1 y1): ").split())
        x2, y2 = map(int, input("Enter bottom-right corner (x2 y2): ").split())
        color = tuple(map(int, input("Enter BGR color (e.g., 0 0 255 for Red): ").split()))
        thickness = int(input("Enter thickness (-1 for filled): "))
        cv2.rectangle(image, (x1, y1), (x2, y2), color, thickness)

    elif choice == 4:
        print("\nPutting Text...")
        text = input("Enter the text: ")
        x, y = map(int, input("Enter bottom-left corner of text (x y): ").split())
        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = float(input("Enter font scale (e.g., 1.0): "))
        color = tuple(map(int, input("Enter BGR color (e.g., 255 255 255 for White): ").split()))
        thickness = int(input("Enter thickness: "))
        cv2.putText(image, text, (x, y), font, font_scale, color, thickness, cv2.LINE_AA)

    else:
        print("Invalid choice!")

    
    cv2.imshow("Edited Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    
    save = input("Do you want to save the edited image? (yes/no): ").strip().lower()
    if save == "yes":
        save_path = input("Enter path to save (with filename and extension): ")
        cv2.imwrite(save_path, image)
        print(f"Image saved at {save_path}")
    else:
        print("Image not saved.")

#chat gpt