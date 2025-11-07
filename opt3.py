import cv2
import numpy as np

# Path to your downloaded video
video_path =  r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
# Open the video file
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# Get FPS
fps = cap.get(cv2.CAP_PROP_FPS)
print(f"Frames per second (FPS): {fps:.4f} second")

# Define new width and height (example: resize to 480x270 for landscape)
new_width, new_height = 480, 270  

# Create CLAHE object (clipLimit controls contrast; tileGridSize affects detail enhancement)
clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Resize the frame
    resized_frame = cv2.resize(frame, (new_width, new_height))

    # Convert to LAB color space (L=lightness, A & B = color components)
    lab = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2LAB)

    # Split LAB channels
    l, a, b = cv2.split(lab)

    # Apply CLAHE only on the Lightness channel
    l_clahe = clahe.apply(l)

    # Merge back enhanced lightness with original A and B channels
    lab_clahe = cv2.merge((l_clahe, a, b))

    # Convert back to BGR for display
    enhanced_frame = cv2.cvtColor(lab_clahe, cv2.COLOR_LAB2BGR)

    # Display enhanced frame
    cv2.imshow('CLAHE Enhanced Video', enhanced_frame)

    # Press 'q' to quit early
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
