#converting an image to grayscale

import cv2 as cv

img=cv.imread('Photos/park.jpg')
cv.imshow("Original",img)

gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY )
cv.imshow('Gray',gray)

#blur (Glaussian blur)
blur = cv.GaussianBlur(img,(9,7),cv.BORDER_DEFAULT) # width and height of kernel for blurring must be positive and odd
cv.imshow("blurred image",blur)


#Edge Cascade
canny = cv.Canny(img,125,175)
cv.imshow("Canny",canny)
# can reduce lines by blurring images
canny = cv.Canny(blur,125,175)
cv.imshow("Canny",canny)


#dilating the image
dilated = cv.dilate(canny,(11,11),iterations=5)
cv.imshow("Dilated",dilated)


#eroding
eroded=cv.erode(dilated,(3,3),iterations=1)
cv.imshow("Eroded",eroded)

#resize reduce dimensions
resized=cv.resize(img,(500,500),interpolation=cv.INTER_AREA)
cv.imshow("Resized(small)",resized)

#resize increase dimensions
resized=cv.resize(img,(1500,1500),interpolation=cv.INTER_LINEAR)
cv.imshow("Resized(enalarged)",resized)

cv.waitKey(0)
