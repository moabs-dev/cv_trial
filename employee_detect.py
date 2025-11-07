import cv2

# === CONFIG ===
video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
output_frame_path = "frame_40min_resized.jpg"
output_roi_path = r"roi-machine_area.jpg"
new_width, new_height = 480, 270
target_minute = 40  # ⏱ jump to 40-min mark

# === STEP 1: Open and Resize Frame ===
cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
    print("❌ Error: Could not open video.")
    exit()

fps = cap.get(cv2.CAP_PROP_FPS)
frame_no = int(fps * target_minute * 60)
cap.set(cv2.CAP_PROP_POS_FRAMES, frame_no)

ret, frame = cap.read()
if not ret:
    print(f"❌ Could not read frame at {target_minute} minutes.")
    cap.release()
    exit()

# Resize the frame for consistency
frame_resized = cv2.resize(frame, (new_width, new_height))

# Save the full resized frame
cv2.imwrite(output_frame_path, frame_resized)
print(f"✅ Resized frame saved: {output_frame_path}")

# === STEP 2: ROI Selection ===
print("\n👉 Select ROI (drag to select, press ENTER or SPACE to confirm, ESC to cancel)...")
roi = cv2.selectROI("Select ROI", frame_resized)

# Extract and save ROI
x, y, w, h = roi
roi_cropped = frame_resized[int(y):int(y+h), int(x):int(x+w)]

# Save ROI image
cv2.imwrite(output_roi_path, roi_cropped)
print(f"✅ ROI saved as: {output_roi_path}")
print(f"📍 ROI coordinates: x={x}, y={y}, width={w}, height={h}")

cv2.destroyAllWindows()
cap.release()
