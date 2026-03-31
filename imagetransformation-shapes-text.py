'''
The program is written to create shape and add text to it
'''
import cv2
import numpy as np

image_path = 'image/nature1.jpg'

#creating a blank image
img_canvas = np.zeros((400,400, 3), np.uint8)

#Drawing green rectangle
cv2.rectangle(img_canvas, (50,50), (400,400), (0,255,0), 3)

#Draw a filled blue rectangle
cv2.rectangle(img_canvas, (250,50), (450,200), (255,0,0), -1)

#Draw a red circle
cv2.circle(img_canvas, (125,325), 75, (0,0,255), -1)

#Draw a thick purple line
cv2.line(img_canvas, (50, 450), (450, 450), (255, 0, 255), 5)

# 6. Add text
font = cv2.FONT_HERSHEY_SIMPLEX
cv2.putText(img_canvas, 'Open CV Shapes & Text', (10, 40), font, 1,
(255, 255, 255), 2, cv2.LINE_AA)
cv2.putText(img_canvas, 'Hello!', (280, 250), font, 1.5, (0, 165,
255), 3, cv2.LINE_AA) # Orange text

cv2.imshow('Shapes & Text', img_canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()