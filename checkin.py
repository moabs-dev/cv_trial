# import cv2

# # Path to your video file
# video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"

# # Create a VideoCapture object
# cap = cv2.VideoCapture(video_path)

# # Check if the video opened successfully
# if not cap.isOpened():
#     print("Error: Could not open video.")
# else:
#     while True:
#         ret, frame = cap.read()
#         if not ret:
#             break  # Exit loop if no frame is returned

#         # Display the frame
#         cv2.imshow('Video Frame', frame)

#         # Press 'q' to exit early
#         if cv2.waitKey(25) & 0xFF == ord('q'):
#             break

# # Release the video capture object and close display window
# cap.release()
# cv2.destroyAllWindows()

import cv2

# --- CONFIG ---
video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
output_image = "reference_frame_40min.jpg"
roi_coords = [(69, 62), (270, 45), (83, 243), (275, 237)]  # top-left, top-right, bottom-left, bottom-right

# --- OPEN VIDEO ---
cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

# --- GET FPS & SEEK TO 40 MIN (2400s) ---
fps = cap.get(cv2.CAP_PROP_FPS)
frame_number = int(2400 * fps)  # 40 minutes * fps
cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)

ret, frame = cap.read()
if not ret:
    print("Error: Could not read frame at 40 min.")
    cap.release()
    exit()

# --- CROP ROI (based on bounding box from given coordinates) ---
x_min = min(p[0] for p in roi_coords)
x_max = max(p[0] for p in roi_coords)
y_min = min(p[1] for p in roi_coords)
y_max = max(p[1] for p in roi_coords)

roi_frame = frame[y_min:y_max, x_min:x_max]

# --- SAVE & SHOW ---
cv2.imwrite(output_image, roi_frame)
print(f"✅ Reference frame saved as: {output_image}")

cv2.imshow("Reference ROI (40 min)", roi_frame)
cv2.waitKey(0)
cv2.destroyAllWindows()

cap.release()

