import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

# Load grayscale image
img = cv.imread("input_assets/dullcat.png", cv.IMREAD_GRAYSCALE)

# Histogram Equalization (HE)
equiImg = cv.equalizeHist(img)
cv.imshow("Equilized Image",equiImg)

# CLAHE
clahe_obj = cv.createCLAHE(clipLimit=3, tileGridSize=(10, 10))
clahe_img = clahe_obj.apply(img)

# M-CLAHE: CLAHE + brightness preservation
clahe_obj2 = cv.createCLAHE(clipLimit=3, tileGridSize=(8, 8))
clahe_img2 = clahe_obj2.apply(img)
mean_original = np.mean(img)
mean_clahe = np.mean(clahe_img2)
mclahe_img = np.clip(clahe_img2 - mean_clahe + mean_original, 0, 255).astype(np.uint8)

# Compute histograms and cumulative histograms
hist_orig = cv.calcHist([img], [0], None, [256], [0, 256])
cum_orig = hist_orig.cumsum()
cumNorm_orig = cum_orig * float(hist_orig.max()) / cum_orig.max()

hist_he = cv.calcHist([equiImg], [0], None, [256], [0, 256])
cum_he = hist_he.cumsum()
cumNorm_he = cum_he * float(hist_he.max()) / cum_he.max()

hist_clahe = cv.calcHist([clahe_img], [0], None, [256], [0, 256])
cum_clahe = hist_clahe.cumsum()
cumNorm_clahe = cum_clahe * float(hist_clahe.max()) / cum_clahe.max()

hist_mclahe = cv.calcHist([mclahe_img], [0], None, [256], [0, 256])
cum_mclahe = hist_mclahe.cumsum()
cumNorm_mclahe = cum_mclahe * float(hist_mclahe.max()) / cum_mclahe.max()

plt.figure(figsize=(12, 10))

plt.subplot(4, 2, 1)
plt.imshow(img, cmap='gray')
plt.title("Original Image")
plt.axis('off')
plt.subplot(4, 2, 2)
plt.plot(hist_orig, color='r')
plt.plot(cumNorm_orig, color='b')
plt.title("Original Histogram")
plt.xlabel('Pixel intensity')
plt.ylabel('No. of pixels')

# Histogram Equalization
plt.subplot(4, 2, 3)
plt.imshow(equiImg, cmap='gray')
plt.title("Histogram Equalization")
plt.axis('off')
plt.subplot(4, 2, 4)
plt.plot(hist_he, color='r')
plt.plot(cumNorm_he, color='b')
plt.title("HE Histogram")
plt.xlabel('Pixel intensity')
plt.ylabel('No. of pixels')

# CLAHE
plt.subplot(4, 2, 5)
plt.imshow(clahe_img, cmap='gray')
plt.title("CLAHE Image")
plt.axis('off')
plt.subplot(4, 2, 6)
plt.plot(hist_clahe, color='r')
plt.plot(cumNorm_clahe, color='b')
plt.title("CLAHE Histogram")
plt.xlabel('Pixel intensity')
plt.ylabel('No. of pixels')

# M-CLAHE
plt.subplot(4, 2, 7)
plt.imshow(mclahe_img, cmap='gray')
plt.title("M-CLAHE Image")
plt.axis('off')
plt.subplot(4, 2, 8)
plt.plot(hist_mclahe, color='r')
plt.plot(cumNorm_mclahe, color='b')
plt.title("M-CLAHE Histogram")
plt.xlabel('Pixel intensity')
plt.ylabel('No. of pixels')

plt.tight_layout()
plt.show()

cv.waitKey(0)
cv.destroyAllWindows()

