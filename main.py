import os
import cv2
import numpy as np

def generate_synthetic_image(filename="input.png"):
    """Generates a synthetic test image with a bright light source and gradients."""
    height, width = 400, 600
    # Create a smooth radial gradient background
    y, x = np.ogrid[:height, :width]
    center_y, center_x = height // 2, width // 2
    
    # Base gradient
    img = np.zeros((height, width, 3), dtype=np.uint8)
    img[:, :, 0] = np.clip(255 - (x * 0.3), 0, 255).astype(np.uint8)
    img[:, :, 1] = np.clip(255 - (y * 0.3), 0, 255).astype(np.uint8)
    img[:, :, 2] = np.clip(100 + (x * 0.2), 0, 255).astype(np.uint8)

    # Draw some bright synthetic highlights (e.g., sun glints)
    cv2.circle(img, (center_x, center_y), 40, (255, 255, 255), -1)
    cv2.circle(img, (center_x - 120, center_y - 80), 20, (240, 255, 255), -1)
    cv2.circle(img, (center_x + 150, center_y + 100), 15, (255, 240, 255), -1)

    # Add some random noise
    noise = np.random.randint(0, 50, (height, width, 3), dtype=np.uint8)
    img = cv2.add(img, noise)

    cv2.imwrite(filename, img)
    print(f"Generated synthetic test image: {filename}")

def main():
    input_path = "input.png"
    output_path = "output_highlights.png"

    # Ensure an input image exists (generate one if missing)
    if not os.path.exists(input_path):
        generate_synthetic_image(input_path)

    # Load the image
    img = cv2.imread(input_path)
    if img is None:
        raise FileNotFoundError(f"Could not load image from {input_path}")

    # Convert to grayscale to evaluate intensity
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Flatten the grayscale array to find the threshold for the top 1% brightest pixels
    flat_gray = gray.flatten()
    k = max(1, int(len(flat_gray) * 0.01))
    
    # Find the threshold value of the top 1% brightest pixels
    threshold_value = np.partition(flat_gray, -k)[-k]

    # Create a binary mask where pixels are at or above the threshold
    mask = gray >= threshold_value

    # Create a black canvas of the same dimensions
    canvas = np.zeros_like(gray)

    # Set the top 1% brightest pixel locations to white (255) on the black canvas
    canvas[mask] = 255

    # Save the output visualization
    cv2.imwrite(output_path, canvas)
    print(f"Successfully processed image. Highlight map saved to {output_path}")

if __name__ == "__main__":
    main()