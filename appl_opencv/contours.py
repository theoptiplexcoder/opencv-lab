import cv2

def showimg(img):
    cv2.imshow('Image', img)
    cv2.waitKey(0)


#Contours are used to outline certain regions of interest

img = cv2.imread('input_assets/fireFilter.png')
gray = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
_,thresh = cv2.threshold(gray,80,255,cv2.THRESH_BINARY)

cnts, hir = cv2.findContours(thresh,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)

# CHAIN_APPROX_NONE plots all points on countour lines without approximation
# RETR_LIST retrieves all contours without any hierarchical relationship


img=cv2.drawContours(img,cnts,-1,(255,0,0),4)

showimg(img)

# find area of the contours



#
#cnts,_ = cv2.findContours(thresh,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
#
#for c in cnts:
#    a = cv2.contourArea(c)
#    if a > 10000:
#        print(a)
#        cv2.drawContours(img, [c],0,(240,0,0), 3)
#
#showimg(img)
