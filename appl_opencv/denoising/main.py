import cv2 as cv
import matplotlib.pyplot as plt

#gaussian blur
#median blur
#bilateral filter - considering the space betweeen pixels and intensity of pixels
def denoise_image(image_path):
    noisy_image = cv.imread(image_path)
    noisy_image_rgb = cv.cvtColor(noisy_image,cv.COLOR_BGR2RGB)

    gaussian_denoised_img = cv.GaussianBlur(noisy_image,(5,5),0)
    gaussian_denoised_img_rgb = cv.cvtColor(gaussian_denoised_img,cv.COLOR_BGR2RGB)

    median_denoised_img = cv.medianBlur(noisy_image,5)
    median_denoised_img_rgb = cv.cvtColor(median_denoised_img,cv.COLOR_BGR2RGB)

    bilateral_denoised_img = cv.bilateralFilter(noisy_image,9,75,75)
    bilateral_denoised_img_rgb = cv.cvtColor(gaussian_denoised_img,cv.COLOR_BGR2RGB)

    plt.figure(figsize=(15,10))
    plt.subplot(2,2,1)
    plt.title("Noisy")
    plt.imshow(noisy_image_rgb)
    plt.axis('off')


    plt.subplot(2,2,2)
    plt.title("Gaussian Blur")
    plt.imshow(gaussian_denoised_img_rgb)
    plt.axis('off')


    plt.subplot(2,2,3)
    plt.title("Median Blur")
    plt.imshow(median_denoised_img)
    plt.axis('off')

    plt.subplot(2,2,1)
    plt.title("Bilateral Filter Blur")
    plt.imshow(bilateral_denoised_img_rgb)
    plt.axis('off')


    plt.show()


denoise_image("input_assets/woman_noise.jpeg")

denoise_image("input_assets/balloons_noisy.png")



