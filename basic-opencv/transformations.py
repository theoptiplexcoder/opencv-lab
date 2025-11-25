import cv2 as cv
import numpy as np


#translation - shaping imaage along x-y axes
img=cv.imread("Photos/park.jpg")

def translate(img,x,y):
    transMat=np.float32([[1,0,x],[0,1,y]])
    dimensions = (img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dimensions)

#note
# -x ==> left
# x ==> right
# -y ==> Up
# y ==> Down

translated = translate(img,-100,100)
cv.imshow("Translated",translated)


#rotation
def rotate(img,angle,rotPoint=None):
    (height,width) = img.shape[:2]
    if rotPoint is None:
        rotPoint = (width//2,height//2)

    rotMat=cv.getRotationMatrix2D(rotPoint,angle,1.0)
    dimensions = (width,height)

    return cv.warpAffine(img,rotMat,dimensions)

rotated=rotate(img,45)

cv.imshow("Rotate",rotated)


#flip
flip_vert = cv.flip(img, 0)   # Vertical flip
flip_horz = cv.flip(img, 1)   # Horizontal flip
flip_both = cv.flip(img, -1)  # Both directions

cv.imshow("Vertical Flip", flip_vert)
cv.imshow("Horizontal Flip", flip_horz)
cv.imshow("Both Flips", flip_both)


#cropping an image
cropped=img[200:426,300:500,:]

cv.imshow('Cropped',cropped)
cv.waitKey(0)
