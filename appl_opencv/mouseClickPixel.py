import cv2

image_path = "input_assets/coins.jpg"  
gray = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

if gray is None:
    print("Failed to load image.")
    exit()

thresh_value = 235
max_value = 255

def check_threshold(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        pixel_intensity = gray[y, x]  
        thresholded_pixel = 0 if pixel_intensity > thresh_value else max_value
        print(f"Clicked at ({x}, {y}) - Original: {pixel_intensity}, Thresholded: {thresholded_pixel}")

cv2.namedWindow("Gray Image")
cv2.setMouseCallback("Gray Image", check_threshold)

while True:
    cv2.imshow("Gray Image", gray)
    key = cv2.waitKey(1) & 0xFF
    if key == 27:  
        break

cv2.destroyAllWindows()
