import cv2

img=cv2.imread('input_assets/img.jpg',0)
# img=cv2.imread('input_assets/img.jpg',0) #if image is grayscale


cv2.imshow("Image",img)

cv2.imwrite('output_assets/grayscale.jpg',img)

k=cv2.waitKey(0)
if k==27:
    cv2.destroyAllWindows()


