
import cv2
import os

# Create output folder
os.makedirs("output", exist_ok=True)

# Read weather heatmap image
img = cv2.imread("output/temperature_heatmap.png")

if img is None:
    print("Image not found!")
    exit()

print("Image loaded successfully")

# 1. Original Image
cv2.imshow("Original Weather Heatmap", img)

# 2. Grayscale Conversion
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

cv2.imshow("Grayscale Image", gray)

# 3. Gaussian Blur
blur = cv2.GaussianBlur(gray, (5, 5), 0)

cv2.imshow("Gaussian Blur", blur)

# 4. Edge Detection
edges = cv2.Canny(gray, 50, 150)

cv2.imshow("Edge Detection", edges)

# 5. Image Resize
resized = cv2.resize(img, (800, 600))

cv2.imshow("Resized Image", resized)

# Apply thresholding
ret, threshold = cv2.threshold(
    gray,
    150,
    255,
    cv2.THRESH_BINARY
)

cv2.imshow("Temperature Threshold", threshold)

cv2.imwrite("output/threshold.png", threshold)

cv2.waitKey(0)
cv2.destroyAllWindows()

# Save processed images
cv2.imwrite("output/grayscale.png", gray)
cv2.imwrite("output/blur.png", blur)
cv2.imwrite("output/edges.png", edges)
cv2.imwrite("output/resized.png", resized)

print("All image processing operations completed!")

cv2.waitKey(0)
cv2.destroyAllWindows()
