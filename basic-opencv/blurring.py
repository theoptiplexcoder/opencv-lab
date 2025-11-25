import cv2 as cv


img=cv.imread('Photos/cats.jpg')
cv.imshow("Cats",img)

"""
in cv.blur()  the middle box of the kernel is the
is the average of the pixel intensities surrounding 8 pixels in
a 3x3 kernel box
"""
blur=cv.blur(img,(3,3))
cv.imshow('Blurred',blur)

"""
in cv.GaussianBlur() the middle box of the kernel is the average
of the other pixel values allocate by opencv such that it provides
natural blur
"""
                               #  (image,kernel_size,std_in_x)
gauss=cv.GaussianBlur(img,(3,3),0)
cv.imshow('Gaussian',gauss)

"""
Same thing where middle box is the median of other boxes.
Useful to remove noise
"""
median=cv.medianBlur(img,3)
cv.imshow('Median Blur',median)

"""
Bilateral blurring
Used in large opencv projects. Blurs image by retaining the edges
in the image
"""
bilateral = cv.bilateralFilter(img,5,15,15 )
cv.imshow('Bilateral',bilateral)
cv.waitKey(0)