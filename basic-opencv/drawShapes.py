import cv2 as cv
import numpy as np

blank = np.zeros((500,500,3),dtype='uint8')

cv.imshow('Blank',blank)

#point the image to certain color
blank1=blank.copy()
blank1[:] = 0,255,0
cv.imshow('Green',blank1)


  # rectangle
blank2 = blank.copy()
cv.rectangle(blank2,(0,0),(250,500), (0,255,0),thickness=-1)
cv.imshow('rectangle',blank2)



#circle
blank3=blank.copy()
cv.circle(blank3,(blank3.shape[1]//2,blank3.shape[0]//2),40,(255,0,0),3)
cv.imshow('circle',blank3)


#line
blank4=blank.copy()
cv.line(blank4, (100,250),(300,300),(0,255,0),3)
cv.imshow('line',blank4)


#text
cv.putText(blank, 'Hellow', (255,225), cv.FONT_HERSHEY_COMPLEX_SMALL, 1.0, (0,255,0), 2)
cv.imshow('text',blank)
cv.waitKey(0)