import cv2 as cv


def resize(frame,scale=0.2):
    height = int(frame.shape[0] * scale)
    weight = int(frame.shape[1] * scale)
    dimensions = (weight,height)

    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)


image = cv.imread('Photos/cat_large.jpg')
cv.imshow("Large", image)
resized_image = resize(image)

cv.imshow("small", resized_image)

cv.waitKey(0)
