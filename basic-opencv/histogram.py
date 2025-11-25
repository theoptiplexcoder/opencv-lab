import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

img=cv.imread('Photos/cats.jpg')
cv.imshow("Original",img)

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("GRY",gray)


# Grayscale histogram
gray_hist = cv.calcHist([gray], [0], None, [256], [0, 256])
plt.figure()
plt.title("Grayscale Histogram")
plt.xlabel('Bins')
plt.ylabel('Number of pixels')
plt.plot(gray_hist)  # Use plot, NOT polar
plt.xlim([0, 256])
plt.savefig('histogram_output.png')


blank=np.zeros(img.shape[:2],dtype='uint8')
cv.imshow("blank",blank)

mask=cv.circle(blank,(img.shape[1]//2,img.shape[0]//2),100,255,-1)
cv.imshow('Mask',mask)


masked=cv.bitwise_and(gray,gray,mask=mask)
cv.imshow('Masked',masked)


masked_hist = cv.calcHist([gray], [0], mask, [256], [0, 256])
plt.figure()
plt.title("Masked Histogram")
plt.xlabel('Bins')
plt.ylabel('Number of pixels')
plt.plot(masked_hist)  # Use plot, NOT polar
plt.xlim([0, 256])
plt.savefig('histogram_output_masked.png')




#color_histogram
plt.figure()
plt.title("Color Histogram")
plt.xlabel('Bins')
plt.ylabel('Number of pixels')
colors=('b','g','r')
for i,col in enumerate(colors):
    hist=cv.calcHist([img],[i],None,[256],[0,256])
    plt.plot(hist,color=col)
    plt.xlim([0,256])
plt.xlim([0, 256])
plt.savefig('histogram_output_color.png')

 
cv.waitKey(0)