import numpy as np
import cv2 as cv

cap = cv.VideoCapture(0)

fourcc = cv.VideoWriter_fourcc('Y','8','0','0')
out=cv.VideoWriter('output.avi',fourcc,20.0,(640,480),isColor=False)

if not cap.isOpened():
    print("Cannot open camera")
    exit()
while True:
    ret, frame = cap.read()
    if not ret:
        print("Cannot receive frame.Exiting...")
        break
    frame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    out.write(frame)

    cv.imshow('frame',frame)

    if(cv.waitKey(1) == 27):
        break

cap.release()
out.release()
cv.destroyAllWindows()
