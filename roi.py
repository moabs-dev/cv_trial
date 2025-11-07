# import cv2

# # Path to your video
# video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"

# # Open the video
# cap = cv2.VideoCapture(video_path)

# if not cap.isOpened():
#     print("❌ Error: Could not open video.")
#     exit()

# # Get FPS and total frames
# fps = cap.get(cv2.CAP_PROP_FPS)
# total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
# print(f"🎞 FPS: {fps}, Total Frames: {total_frames}")

# # Calculate the frame number for 40 minutes
# target_time_sec = 40 * 60  # 40 minutes
# target_frame = int(target_time_sec * fps)

# if target_frame >= total_frames:
#     print("⚠️ Video shorter than 40 minutes.")
#     cap.release()
#     exit()

# # Go to that frame
# cap.set(cv2.CAP_PROP_POS_FRAMES, target_frame)

# # Read the frame
# ret, frame = cap.read()
# if not ret:
#     print("❌ Could not read frame.")
#     cap.release()
#     exit()

# # --- Resize to landscape (your preferred size) ---
# new_width, new_height = 720, 480
# resized_frame = cv2.resize(frame, (new_width, new_height))

# # --- Display and Save ---
# cv2.imshow("40-Minute Resized Frame", resized_frame)
# cv2.imwrite("frame_40min_resized.jpg", resized_frame)
# print("✅ Saved as 'frame_40min_resized.jpg'")

# cv2.waitKey(0)
# cv2.destroyAllWindows()
# cap.release()

# import cv2

# # Load your image (from the frame you sent)
# image_path = r"C:\Users\PMLS\OneDrive\Desktop\cv_trial_prj\frame_40min_resized.jpg"
# img = cv2.imread(image_path)

# # Let user select ROI
# r = cv2.selectROI("Select ROI - Press ENTER or SPACE to confirm, ESC to cancel", img)

# # Crop and save
# roi_cropped = img[int(r[1]):int(r[1]+r[3]), int(r[0]):int(r[0]+r[2])]
# cv2.imwrite("roi_machine_area.jpg", roi_cropped)

# cv2.imshow("Cropped ROI", roi_cropped)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# print(f"✅ ROI saved as roi_machine_area.jpg")
# print(f"ROI coordinates: x={r[0]}, y={r[1]}, width={r[2]}, height={r[3]}")

import cv2
import os

# --- Settings ---
video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
resize_width, resize_height = 720, 480
roi_coords = (118, 135, 299, 249)  # x, y, w, h

# --- Step 1: Open video and go to 40th minute frame ---
cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS)
frame_40min = int(fps * 60 * 40)  # 40 minutes → frame number

cap.set(cv2.CAP_PROP_POS_FRAMES, frame_40min)
ret, frame = cap.read()

if not ret:
    raise RuntimeError("❌ Could not extract 40th-minute frame.")

# --- Step 2: Resize frame ---
frame_resized = cv2.resize(frame, (resize_width, resize_height))

# --- Step 3: Crop ROI using given coordinates ---
x, y, w, h = roi_coords
roi = frame_resized[y:y+h, x:x+w]

# --- Step 4: Save and show both ---
os.makedirs("roi", exist_ok=True)
roi_path = os.path.join("roi", "roi_from_40min_fixed.jpg")
cv2.imwrite(roi_path, roi)

print(f"✅ 40th-minute frame resized and cropped ROI saved at: {roi_path}")
print(f"Coordinates used: x={x}, y={y}, w={w}, h={h}")

cv2.imshow("40-min Full Frame (Resized)", frame_resized)
cv2.imshow("Cropped ROI", roi)
cv2.waitKey(0)
cv2.destroyAllWindows()
