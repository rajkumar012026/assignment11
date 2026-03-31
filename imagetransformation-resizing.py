'''
The program is written to resize the image in terms of its ratio
'''
import cv2
import numpy as np

image_path = 'image/nature1.jpg'

img = cv2.imread(image_path)

if img is None:
    print("Error: Image not loaded for resizing.")
else:
    original_height, original_width,  _ = img.shape
    print(f"Original Dimensions: {original_width}x{original_height}")
    #resizing based on a new width while maintaining aspect ratio
    new_width = 400
    aspect_ratio = original_width / original_height
    new_height = int(new_width / aspect_ratio)
    dim_by_width = (new_width, new_height)
    resized_by_width = cv2.resize(img, dim_by_width, interpolation=cv2.INTER_AREA)
    print(f"Resized new width {new_width}:{resized_by_width.shape[1]}x{resized_by_width.shape[0]}")
    #resizing by new height while maintaining aspect ratio
    new_height_alt = 300
    aspect_ratio_alt = original_width / original_height
    new_width_alt = int(new_height_alt * aspect_ratio_alt)
    #calculate new width
    dim_by_height = (new_width_alt, new_height_alt)
    resized_by_height = cv2.resize(img, dim_by_height, interpolation=cv2.INTER_AREA)
    print(f"Resized by new height ({new_height_alt}):{resized_by_height.shape[1]}x{resized_by_height.shape[0]}")
    cv2.imshow('Original', img)
    cv2.imshow(f'Resized (Width={new_width})', resized_by_width)
    cv2.imshow(f'Resized (Height={new_height_alt})', resized_by_height)

    cv2.waitKey(0)
    cv2.destroyAllWindows()