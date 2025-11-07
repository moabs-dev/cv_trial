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

    # ---------- Histogram Equalization ----------
    # Convert BGR → YCrCb (Y = luminance)
    ycrcb = cv2.cvtColor(resized_frame, cv2.COLOR_BGR2YCrCb)

    # Equalize the Y (luminance) channel
    ycrcb[:, :, 0] = cv2.equalizeHist(ycrcb[:, :, 0])

    # Convert back to BGR
    equalized_frame = cv2.cvtColor(ycrcb, cv2.COLOR_YCrCb2BGR)
    # --------------------------------------------

    # Display the equalized frame
    cv2.imshow('Histogram Equalized Video', equalized_frame)

    # Press 'q' to quit early
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

# Release video and close window
cap.release()
cv2.destroyAllWindows()
