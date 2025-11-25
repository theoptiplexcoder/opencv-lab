#countours are lines or curves or continuous points along
# the boundary of an object

import cv2 as cv
import numpy as np

img=cv.imread("Photos/cats.jpg")
cv.imshow("Cats",img)

blank=np.zeros(img.shape,dtype='uint8')
cv.imshow('Blank',blank)


gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("GRAY Cats",gray)

blur=cv.GaussianBlur(gray,(5,5),cv.BORDER_DEFAULT)
cv.imshow("Blurred",blur)


canny = cv.Canny(blur,125,175)
cv.imshow("Canny Cats",canny)


# ret,thresh = cv.threshold(gray,125,255,cv.THRESH_BINARY)
# cv.imshow("THresh",thresh)


contours,hierarchies = cv.findContours(canny,cv.RETR_LIST,cv.CHAIN_APPROX_SIMPLE)
print(f"{len(contours)} contours found!")

cv.drawContours(blank,contours,-1,(0,0,255),1)
cv.imshow('Contours drawn',blank)
# RETR_LIST - lists all contours
#RETR_EXTERNAL - lists all external contours
#RETR_TREE - provides hierarchical contours

cv.waitKey(0)

