import cv2

# Read the image
img = cv2.imread("images/download.jpg")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Blur the image
blurred = cv2.GaussianBlur(gray, (7, 7), 0)

# Detect edges
edges = cv2.Canny(blurred, 50, 150)

# Display results
cv2.imshow("Original", img)
cv2.imshow("Gray", gray)
cv2.imshow("Blurred", blurred)
cv2.imshow("Edges", edges)

# Wait until a key is pressed
cv2.waitKey(0)
cv2.destroyAllWindows()