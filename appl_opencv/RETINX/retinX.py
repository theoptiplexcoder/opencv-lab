import cv2
import numpy as np
import matplotlib.pyplot as plt

def single_scale_retinex(img_bgr, sigma=80):
    """
    Applies Single-Scale Retinex (SSR) to enhance an image.

    Args:
        img_bgr (numpy.ndarray): The input image in BGR format.
        sigma (int): Standard deviation of the Gaussian filter.
                     Controls the "scale" of illumination estimation.
                     Larger sigma means smoother illumination, more contrast.

    Returns:
        numpy.ndarray: The enhanced image in BGR format.
    """
    # 1. Convert to LAB color space to work on the L (luminance) channel
    lab_image = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)
    L_channel, a_channel, b_channel = cv2.split(lab_image)

    # Convert L channel to float for logarithmic operations
    #Purpose : Compressing the pixel values to workable range.

    L_float = np.float64(L_channel) + 1.0 # Add 1 to avoid log(0)


    # 2. Apply logarithmic transformation to the L channel
    log_L = np.log(L_float)

    # 3. Estimate illumination component using a Gaussian blur
    # Smooths out all the tiny details
    illumination = cv2.GaussianBlur(L_float, (0, 0), sigma)
    log_illumination = np.log(illumination + 1.0) # Add 1 to avoid log(0)

    # 4. Calculate reflectance (R = L / I) in the logarithmic domain (log(R) = log(L) - log(I))
    # Purpose : removing the illumination(uneven light) with reflectance (independent of lighting)
    log_reflectance = log_L - log_illumination

    # 5. Apply inverse logarithmic transformation to get the enhanced L channel
    # Normalize and scale to 0-255 range for display
    enhanced_L = np.exp(log_reflectance)
    enhanced_L = cv2.normalize(enhanced_L, None, 0, 255, cv2.NORM_MINMAX)
    enhanced_L = np.uint8(enhanced_L)

    # 6. Merge the enhanced L channel with original A and B channels
    final_lab = cv2.merge([enhanced_L, a_channel, b_channel])

    # 7. Convert back to BGR color space
    enhanced_bgr = cv2.cvtColor(final_lab, cv2.COLOR_LAB2BGR)

    return enhanced_bgr

def display_images(original, processed, title_original="Original Image", title_processed="Retinex Processed"):
    """
    Displays the original and processed images side by side.
    """
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))

    axes[0].imshow(cv2.cvtColor(original, cv2.COLOR_BGR2RGB))
    axes[0].set_title(title_original)
    axes[0].axis('off')

    axes[1].imshow(cv2.cvtColor(processed, cv2.COLOR_BGR2RGB))
    axes[1].set_title(title_processed)
    axes[1].axis('off')

    plt.tight_layout()
    plt.show()

# --- Example Usage ---
if __name__ == "__main__":
    # Load an image (replace with your image path)
    image_path = "input_assets/dullcat.png" # Using the dullcat.png image

    try:
        original_image = cv2.imread(image_path)
        if original_image is None:
            raise FileNotFoundError(f"Image not found at {image_path}")

        # Apply Single-Scale Retinex
        # Experiment with different sigma values (e.g., 15, 80, 200)
        processed_image = single_scale_retinex(original_image, sigma=80)

        # Display the results
        display_images(original_image, processed_image)

    except Exception as e:
        print(f"An error occurred: {e}")


"""
1.Separate Brightness from Color: We converted the image to LAB to isolate the L (luminance) channel.

2. Compress the Range: We used a logarithm to handle the wide range of brightness values.

3. Estimate the Lighting: We blurred the L channel to get a smooth, general approximation of the image's lighting, or "illumination."

4. Isolate the Object: We subtracted the "illumination" from the log-transformed image to isolate the true colors and details, or "reflectance."

5. Rebuild the Image: We reversed the log transform, normalized the values, and merged the enhanced brightness back with the original colors to create the final image 🖼️.
"""