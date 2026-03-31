'''
The program is written to calculate the gradient magnitude and orientation of the image
'''
import cv2
import numpy as np

img_org = cv2.imread('image/nature4.jpg',cv2.IMREAD_GRAYSCALE)
img = cv2.resize(img_org, (300, 300))

if img is None:
    print("Error: Image not loaded for Sobel/Laplacian.")
else:
    # Sobel in X direction
    sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
    sobelx = np.uint8(np.absolute(sobelx)) # Convert back to 8-bit
    # Sobel in Y direction
    sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
    sobely = np.uint8(np.absolute(sobely)) # Convert back to 8-bit
    # Combine X and Y gradients (approximate magnitude)
    sobel_combined = cv2.addWeighted(sobelx, 0.5, sobely, 0.5, 0)
    # Laplacian
    laplacian = cv2.Laplacian(img, cv2.CV_64F)
    laplacian = np.uint8(np.absolute(laplacian)) # Convert back to 8-bit
    cv2.imshow('Original Grayscale', img)
    cv2.imshow('Sobel X', sobelx)
    cv2.imshow('Sobel Y', sobely)
    cv2.imshow('Sobel Combined', sobel_combined)
    cv2.imshow('Laplacian', laplacian)
    cv2.waitKey(0)
    cv2.destroyAllWindows()