import numpy as np
import cv2 as cv

img=cv.imread('Photos/park.jpg')
cv.imshow("Original",img)

blank = np.zeros(img.shape[:2],dtype="uint8")

b,g,r = cv.split(img)

b=cv.merge([b,blank,blank])
g=cv.merge([blank,g,blank])
r=cv.merge([blank,blank,r])

cv.imshow('Blue',b)
cv.imshow('Green',g)
cv.imshow('Red',r)

# to merge
#merge=cv.merge([b,g,r])
#cv.imshow("Merged",merge)


print(img.shape)
print(b.shape)
print(g.shape)
print(r.shape)


"""
Color channels are RED , GREEN and BLUE
"""''
cv.waitKey(0)
