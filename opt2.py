import cv2
import numpy as np

# Path to your downloaded video
video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"

# Open the video file
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# Get FPS
fps = cap.get(cv2.CAP_PROP_FPS)
print(f"Frames per second (FPS): {fps}")

# Define new width and height (example: resize to 480x270 for landscape)
new_width, new_height = 480, 270  

while True:
    ret, frame = cap.read()
    if not ret:
        break  # Exit when video ends

    # Resize the frame
    resized_frame = cv2.resize(frame, (new_width, new_height))

    # ---------- Color Normalization ----------
    # Convert pixel values from 0–255 to 0–1 (float)
    normalized = resized_frame.astype(np.float32) / 255.0

    # Normalize brightness per channel (mean–std normalization)
    mean = np.mean(normalized, axis=(0,1), keepdims=True)
    std = np.std(normalized, axis=(0,1), keepdims=True)
    normalized = (normalized - mean) / (std + 1e-8)

    # Re-scale back to 0–255 range for display
    normalized = cv2.normalize(normalized, None, 0, 255, cv2.NORM_MINMAX)
    normalized = normalized.astype(np.uint8)
    # -----------------------------------------

    # Display normalized frame
    cv2.imshow('Color Normalized Video', normalized)

    # Press 'q' to quit early
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

# Release video and close window
cap.release()
cv2.destroyAllWindows()
