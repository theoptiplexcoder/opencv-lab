import cv2 as cv
import matplotlib.pyplot as plt
img=cv.imread("input_assets/coins.jpg")

fourcc = cv.VideoWriter_fourcc(*"mp4v")
out=cv.VideoWriter("output_assets/outputCounterThresh.mp4",fourcc,3.33,(290,291))
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)

mask = cv.threshold(gray,200,255,cv.THRESH_BINARY_INV)[1]

cnts,_ = cv.findContours(mask,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_SIMPLE)

n=0
for c in cnts:
    if cv.contourArea(c)>100:
        cv.drawContours(img,[c],0,(0,0,255),2,cv.LINE_AA)
        M=cv.moments(c)
        cx=int(M["m10"]/M["m00"])
        cy=int(M["m01"]/M["m00"])

        cv.putText(img,str(n),(cx,cy),0,1,(0,0,255),2,cv.LINE_AA)
        cv.imshow('img', img)
        out.write(img)
        cv.waitKey(0)
        n+=1

