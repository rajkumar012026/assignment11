'''
The program is written to threshold the image
'''
import cv2

image_path = 'image/nature2.jpg'

# Thresholding works best on grayscale
img_ori = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
img = cv2.resize(img_ori, (100, 100))
if img is None:
    print("Error: Image not loaded for thresholding.")
else:
    # Define threshold value and max value
    thresh_val = 127
    max_val = 255

    # Binary Thresholding
    _, th_binary = cv2.threshold(img, thresh_val, max_val, cv2.THRESH_BINARY)

    # Inverse Binary Thresholding
    _, th_binary_inv = cv2.threshold(img, thresh_val, max_val, cv2.THRESH_BINARY_INV)

    # Truncate Thresholding
    _, th_trunc = cv2.threshold(img, thresh_val, max_val, cv2.THRESH_TRUNC)

    # To Zero Thresholding
    _, th_tozero = cv2.threshold(img, thresh_val, max_val, cv2.THRESH_TOZERO)

    # To Zero Inverse Thresholding
    _, th_tozero_inv = cv2.threshold(img, thresh_val, max_val, cv2.THRESH_TOZERO_INV)

    # Otsu's Binarization (automatically finds optimal threshold)
    # It returns the optimal threshold value too
    ret_otsu, th_otsu = cv2.threshold(img, 0, max_val, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    print(f"Otsu's Threshold: {ret_otsu}")

    cv2.imshow('Original Grayscale', img)
    cv2.imshow('Binary', th_binary)
    cv2.imshow('Binary Inverse', th_binary_inv)
    cv2.imshow('Trunc', th_trunc)
    cv2.imshow('To Zero', th_tozero)
    cv2.imshow('To Zero Inverse', th_tozero_inv)
    cv2.imshow('Otsu Binarization', th_otsu)
    cv2.waitKey(0)
    cv2.destroyAllWindows()