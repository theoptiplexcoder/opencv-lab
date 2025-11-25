import cv2 as cv

# large image
# img = cv.imread('Photos/cat_large.jpg')


img = cv.imread('Photos/cat.jpg')

cv.imshow('Cat', img)

cv.waitKey(0)
