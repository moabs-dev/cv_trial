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

# Define new width and height
new_width, new_height = 480, 270  

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Resize the frame
    resized_frame = cv2.resize(frame, (new_width, new_height))

    # ---------- White Balancing (Gray World Assumption) ----------
    result = resized_frame.astype(np.float32)

    # Compute the average for each channel
    avg_b = np.mean(result[:, :, 0])
    avg_g = np.mean(result[:, :, 1])
    avg_r = np.mean(result[:, :, 2])

    # Compute global average
    avg_gray = (avg_b + avg_g + avg_r) / 3

    # Scale each channel to make average equal to global gray
    scale_b = avg_gray / (avg_b + 1e-8)
    scale_g = avg_gray / (avg_g + 1e-8)
    scale_r = avg_gray / (avg_r + 1e-8)

    result[:, :, 0] *= scale_b
    result[:, :, 1] *= scale_g
    result[:, :, 2] *= scale_r

    # Clip pixel values to [0,255]
    result = np.clip(result, 0, 255).astype(np.uint8)
    # -------------------------------------------------------------

    # Display corrected frame
    cv2.imshow('White Balanced Video', result)

    # Press 'q' to quit early
    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

# Release video and close window
cap.release()
cv2.destroyAllWindows()
