import cv2 as cv
import numpy as np

img=cv.imread("Photos/park.jpg")
cv.imshow("Cats",img)

#RGB to grayscale
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("GRY",gray)

#BGR to HSV
hsv=cv.cvtColor(img,cv.COLOR_BGR2HSV)
cv.imshow("HSV",hsv)

# BGR to LAB
lab=cv.cvtColor(img,cv.COLOR_BGR2LAB)
cv.imshow("LAB",lab)

#BGR to RGB
rgb=cv.cvtColor(img,cv.COLOR_BGR2RGB)
cv.imshow("RGB",rgb)


#HSV to GRAYSCALE
hsv_bgr = cv.cvtColor(hsv,cv.COLOR_HSV2BGR)
bgr_gray = cv.cvtColor(hsv_bgr,cv.COLOR_BGR2GRAY)


cv.waitKey(0)




"""
Color space - system to represent colors of a pixxel
Ex RGB, BGR, grayscale,HSV(Hue Saturation Value)
"""