import cv2
import numpy as np

img = cv2.imread('input_assets/squares.png')
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
cv2.imshow("HSV",hsv)

#HSV is use because it separates color from brightness

colors = {
    'blue': {
        'lower': np.array([90, 50, 20], dtype=np.uint8),
        'upper': np.array([124, 255, 255], dtype=np.uint8),
        'name': 'blue'
    },
    'yellow': {
        'lower': np.array([20, 50, 20], dtype=np.uint8),
        'upper': np.array([40, 255, 255], dtype=np.uint8),
        'name': 'yellow'
    },
    'green': {
        'lower': np.array([45, 85, 20], dtype=np.uint8),
        'upper': np.array([77, 255, 255], dtype=np.uint8),
        'name': 'green'
    },
    'red': {
        'lower': np.array([175, 100, 50], dtype=np.uint8),
        'upper': np.array([179, 255, 255], dtype=np.uint8),
        'name': 'red'
    },
    'purple': {
        'lower': np.array([130, 50, 20], dtype=np.uint8),
        'upper': np.array([150, 255, 255], dtype=np.uint8),
        'name': 'purple'
    },
}

def countColor(hsv, img, color):
    lower = color['lower']
    upper = color['upper']

    mask = cv2.inRange(hsv, lower, upper) #black & white image where white parts lie between upper and lower value ranges
    cv2.imshow("Mask",mask)


    cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE) #outlines of white regions

    count = 0
    for c in cnts:
        if cv2.contourArea(c) > 100: 
            cv2.drawContours(img, [c], -1, (0, 0, 0), 2, cv2.LINE_AA)

            #mathematical property of shape of contour to find center 
            M = cv2.moments(c)
            if M["m00"] != 0:
                print(M)
                cX = int(M["m10"] / M["m00"])
                cY = int(M["m01"] / M["m00"])
                cv2.putText(img, str(count), (cX - 10, cY + 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2, cv2.LINE_AA)
            count += 1

    print(f"There are in total {count} {color['name']} squares")

for c in colors:
    countColor(hsv, img, colors[c])

cv2.imshow('Detected Squares', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
