import cv2 as cv
import numpy as np


bgr=np.zeros((300,300,3),dtype=np.uint8)

cv.imshow("Black bg",bgr)

cv.waitKey(0)


            # B G R
bgr[:,:,:] = (0,0,255)

cv.imshow("Red bg",bgr)

cv.waitKey(0)


# transforming to RGB

rgb = cv.cvtColor(bgr, cv.COLOR_BGR2RGB)

# RG B
# BG R

#hence blue
cv.imshow("Image", rgb)
cv.waitKey(0)


gray = cv.cvtColor(rgb, cv.COLOR_RGB2GRAY)

cv.imshow("Image", gray)
cv.waitKey(0)

cv.destroyAllWindows()
