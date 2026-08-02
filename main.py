import cv2 
import numpy as np 

def apply_color_filter(image, filter_type):
    filtered = image.copy()
    if filter_type == "red_tint":

    #remove  blue and green channels
        filtered[:, :, 0] = 0  # Blue channel
        filtered[:, :, 1] = 0  # Green channel
    elif filter_type == "blue_tint ":
        #remove green and red channels
        filtered[:, :, 2] = 0  # Red channel
        filtered[:, :, 1] = 0  # Green channel
    elif filter_type == "green_tint":
        #remove red and blue channels
        filtered[:, :, 2] = 0  # Red channel
        filtered[:, :, 0] = 0  # Blue channel
    elif filter_type == "increase_red":
        #increase red channel
        filtered[:, :, 2] = cv2.add(filtered[:, :, 2], 50)  # Increase Red channel
    elif filter_type == "decrease_blue":
        #decrease blue channel
        filtered[:, :, 0] = cv2.subtract(filtered[:, :, 0], 50)  # Decrease Blue channel
    return filtered

# load the image
image = cv2.imread("test1.jpg")

if image is None:
    print("Error: Could not load image.")
else:
    filter_type = "original" #default filter type

    print("""
    Click the following keys to apply filters:
    r - Red Tint
    b - Blue Tint
    g - Green Tint
    i - Increase Red
    d - Decrease Blue
    q - Quit
     """)

    while True:
        filtered_image = apply_color_filter(image, filter_type)
        
        cv2.imshow("Filtered Image", filtered_image)
        key = cv2.waitKey(0) & 0xFF 

        if key == ord('r'):
                filter_type = "red_tint"
        elif key == ord('b'):
                filter_type = "blue_tint"
        elif key == ord('g'):
                filter_type = "green_tint"
        elif key == ord('i'):
                filter_type = "increase_red"
        elif key == ord('d'):
                filter_type = "decrease_blue"
        elif key == ord('q'):
                break
        else:
                print("Invalid keys please use 'r', 'b', 'g', 'i', 'd' or 'q' to quit.")

cv2.destroyAllWindows()