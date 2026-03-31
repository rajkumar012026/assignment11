'''
The program is written to bilateral blurring the image
'''
import cv2
import numpy as np
# Create a noisy image for demonstration (e.g., add salt-and-pepper noise)
img_org = cv2.imread('image/nature4.jpg')
img = cv2.resize(img_org, (300, 300))

if img is None:
    print("Error: Image not loaded for bilateral filter.")
else:
    # Apply Bilateral Filter
    # d=9 (neighborhood diameter), sigmaColor=75 (color similarity),sigmaSpace=75 (spatial closeness)
    bilateral_filtered_img = cv2.bilateralFilter(img, 9, 75, 75)
    cv2.imshow('Original', img)
    cv2.imshow('Bilateral Filtered', bilateral_filtered_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()