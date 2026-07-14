import cv2
import numpy as np

# Load Image
img = cv2.imread("photo.jpg")

# Resize (optional)
img = cv2.resize(img, (600, 600))

# Convert to Gray
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Reduce noise
gray = cv2.medianBlur(gray, 5)

# Detect edges
edges = cv2.adaptiveThreshold(
    gray,
    255,
    cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY,
    9,
    9
)

# Apply cartoon effect
color = cv2.bilateralFilter(img, 9, 300, 300)

# Combine color image with edges
cartoon = cv2.bitwise_and(color, color, mask=edges)

# Show images
cv2.imshow("Original", img)
cv2.imshow("Cartoon Image", cartoon)

# Save image
cv2.imwrite("cartoon_output.jpg", cartoon)

cv2.waitKey(0)
cv2.destroyAllWindows()