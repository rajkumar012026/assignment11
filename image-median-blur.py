'''
The program is written to median blurring the image
'''
import cv2
import numpy as np
# Create a noisy image for demonstration (e.g., add salt-and-pepper noise)
img_org = cv2.imread('image/nature4.jpg')
img = cv2.resize(img_org, (300, 300))
if img is None:
    print("Error: Image not loaded for median blur example.")
    exit()

# Add artificial salt-and-pepper noise
noisy_img = np.copy(img)
num_salt = int(0.01 * img.size)
coords = [np.random.randint(0, i - 1, num_salt) for i in img.shape]
noisy_img[coords[0], coords[1], :] = 255 # Salt
num_pepper = int(0.01 * img.size)
coords = [np.random.randint(0, i - 1, num_pepper) for i in img.shape]
noisy_img[coords[0], coords[1], :] = 0 # Pepper

# Apply Median Blur with a 5x5 kernel
median_blurred_img = cv2.medianBlur(noisy_img, 5)
cv2.imshow('Original Noisy Image', noisy_img)
cv2.imshow('Median Blurred (5x5)', median_blurred_img)

cv2.waitKey(0)
cv2.destroyAllWindows()