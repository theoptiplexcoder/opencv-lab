import cv2 as cv

def showimg(img):
    cv.imshow('Image',img)
    cv.waitKey(0)

img = cv.imread('input_assets/img.jpg',0)

thresh=cv.threshold(img,160,255,cv.THRESH_BINARY)[1]

showimg(img)
showimg(thresh)

print(thresh)


thresh = cv.threshold(img,160,255, cv.THRESH_TRUNC)[1]



showimg(img)

showimg(thresh)


cv.destroyAllWindows()
