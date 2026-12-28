# this is the first prototype for the foot measurement application

import cv2
import numpy as np


image = cv2.imread('images\img2.jpg')
cv2.namedWindow("original image", cv2.WINDOW_NORMAL)
cv2.resizeWindow('original image', 800,600)


gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
# cv2.imshow('original image', image)
lower_white = np.array([100, 200, 200], dtype=np.uint8)
upper_white = np.array([255, 255, 255], dtype=np.uint8)
range = cv2.inRange(image, lower_white, upper_white)

contours = cv2.findContours(range, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[0]

cv2.imshow('original image', gray)
cv2.waitKey(0)
cv2.destroyAllWindows()