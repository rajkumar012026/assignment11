'''
The program is written to detect edge of the image
'''
import cv2

img_org = cv2.imread('image/nature4.jpg',cv2.IMREAD_GRAYSCALE)
img = cv2.resize(img_org, (300, 300))

if img is None:
    print("Error: Image not loaded for Canny edge detection.")
else:
    # Apply Canny Edge Detector
    # Low threshold: 50, High threshold: 150
    edges = cv2.Canny(img, 50, 150)
    cv2.imshow('Original Grayscale', img)
    cv2.imshow('Canny Edges', edges)
    cv2.waitKey(0)
    cv2.destroyAllWindows()