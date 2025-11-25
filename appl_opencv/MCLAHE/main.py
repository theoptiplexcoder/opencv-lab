import cv2
import numpy as np
import matplotlib.pyplot as plt

def apply_clahe_on_L_channel(image_bgr, clip_limit=3.0, tile_grid_size=(8, 8)):
    """
    Applies CLAHE to the L channel of an image in LAB color space.
    
    Args:
        image_bgr (numpy.ndarray): The input image in BGR format.
        clip_limit (float): The contrast limit for CLAHE.
        tile_grid_size (tuple): The grid size for CLAHE.
        
    Returns:
        numpy.ndarray: The processed image in BGR format.
    """
    lab_image = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2LAB)
    l_channel, a_channel, b_channel = cv2.split(lab_image)
    clahe = cv2.createCLAHE(clipLimit=clip_limit, tileGridSize=tile_grid_size)
    clahe_l_channel = clahe.apply(l_channel)
    
    merged_lab = cv2.merge([clahe_l_channel, a_channel, b_channel])
    
    processed_image_bgr = cv2.cvtColor(merged_lab, cv2.COLOR_LAB2BGR)
    
    return processed_image_bgr

def display_images(original_image, processed_image, title1="Original Image", title2="Processed Image"):
    """
    Displays the original and processed images side by side.
    """
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    axes[0].imshow(cv2.cvtColor(original_image, cv2.COLOR_BGR2RGB))
    axes[0].set_title(title1)
    axes[0].axis('off')
    
    axes[1].imshow(cv2.cvtColor(processed_image, cv2.COLOR_BGR2RGB))
    axes[1].set_title(title2)
    axes[1].axis('off')
    
    plt.tight_layout()
    plt.show()

# --- Example Usage ---
if __name__ == "__main__":
    image_path = "input_assets/dullcat.png"
    try:
        #  BGR format
        original_image = cv2.imread(image_path)
        if original_image is None:
            raise FileNotFoundError(f"Image not found at {image_path}")
        
        # Apply the CLAHE function
        processed_image = apply_clahe_on_L_channel(original_image)
        
        # Display the results
        display_images(original_image, processed_image, 
                       title1="Original Image", 
                       title2="Image Processed with Multi-CLAHE")
                       
    except Exception as e:
        print(f"An error occurred: {e}")