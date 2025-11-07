# import cv2
# import numpy as np

# # === CONFIG ===
# video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
# roi_ref_path = r"roi-machine_area.jpg"  # ROI image you created earlier
# new_width, new_height = 480, 270
# diff_threshold = 0.02   # 2% difference means "employee absent"
# frame_skip = 30         # process every 30th frame (~2 seconds if 15 FPS)

# # === LOAD REFERENCE ROI ===
# roi_ref = cv2.imread(roi_ref_path)
# if roi_ref is None:
#     print("❌ Error: Could not load reference ROI image.")
#     exit()

# # Convert to grayscale for difference checking
# roi_ref_gray = cv2.cvtColor(roi_ref, cv2.COLOR_BGR2GRAY)

# # === LOAD VIDEO ===
# cap = cv2.VideoCapture(video_path)
# if not cap.isOpened():
#     print("❌ Error: Could not open video.")
#     exit()

# fps = cap.get(cv2.CAP_PROP_FPS)
# frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
# duration = frame_count / fps
# print(f"🎞 FPS: {fps:.2f}, Duration: {duration/60:.2f} min")

# # ROI coordinates from your selection
# x, y, w, h = 79, 78, 206, 141

# # === PROCESS FRAMES ===
# absence_intervals = []
# absent_start = None
# frame_idx = 0

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break

#     if frame_idx % frame_skip == 0:
#         # Resize to same scale as reference
#         frame_resized = cv2.resize(frame, (new_width, new_height))

#         # Crop the ROI from current frame
#         roi_current = frame_resized[y:y+h, x:x+w]
#         roi_gray = cv2.cvtColor(roi_current, cv2.COLOR_BGR2GRAY)

#         # Ensure both have same size (sometimes one pixel mismatch)
#         if roi_gray.shape != roi_ref_gray.shape:
#             roi_gray = cv2.resize(roi_gray, (roi_ref_gray.shape[1], roi_ref_gray.shape[0]))

#         # Compute absolute difference
#         diff = cv2.absdiff(roi_gray, roi_ref_gray)
#         non_zero = np.count_nonzero(diff)
#         total_pixels = diff.size
#         diff_ratio = non_zero / total_pixels

#         time_sec = frame_idx / fps
#         if diff_ratio < diff_threshold:
#             # Employee absent
#             if absent_start is None:
#                 absent_start = time_sec
#         else:
#             # Employee present again
#             if absent_start is not None:
#                 absent_end = time_sec
#                 absence_intervals.append((absent_start, absent_end))
#                 absent_start = None

#     frame_idx += 1

# # Handle case where video ends while employee still absent
# if absent_start is not None:
#     absence_intervals.append((absent_start, duration))

# cap.release()

# # === PRINT RESULTS ===
# if absence_intervals:
#     print("\n🚫 Detected Absence Intervals (in minutes):")
#     for start, end in absence_intervals:
#         print(f"   From {start/60:.2f} min → {end/60:.2f} min  (Duration: {(end-start):.2f} sec)")
# else:
#     print("\n✅ Employee was present throughout the video.")



# it compares :

# import cv2
# import numpy as np
# import os

# # --- Paths ---
# video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
# ref_path = "roi-machine_area.jpg"
# frame40_path = "frames/frame_40min_resized.jpg"
# first_frame_path = "frames/first_frame_resized.jpg"

# os.makedirs("frames", exist_ok=True)

# # --- Load reference ROI ---
# ref = cv2.imread(ref_path)
# if ref is None:
#     print("❌ Could not load reference ROI image.")
#     exit()

# # --- Open video and capture frames ---
# cap = cv2.VideoCapture(video_path)
# fps = cap.get(cv2.CAP_PROP_FPS)
# frame_40min = int(40 * 60 * fps)  # 40-minute mark
# print(f"🎞 FPS: {fps}, Frame index for 40 min: {frame_40min}")

# # --- Read first frame ---
# cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
# ret1, frame1 = cap.read()
# # --- Read 40-minute frame ---
# cap.set(cv2.CAP_PROP_POS_FRAMES, frame_40min)
# ret2, frame40 = cap.read()
# cap.release()

# if not (ret1 and ret2):
#     print("❌ Could not read required frames.")
#     exit()

# # --- Resize both frames ---
# frame1 = cv2.resize(frame1, (720, 480))
# frame40 = cv2.resize(frame40, (720, 480))

# cv2.imwrite(first_frame_path, frame1)
# cv2.imwrite(frame40_path, frame40)
# print("✅ Both frames saved (first & 40-min).")

# # --- Detect ORB keypoints and descriptors ---
# orb = cv2.ORB_create(1000)
# kp1, des1 = orb.detectAndCompute(frame1, None)
# kp2, des2 = orb.detectAndCompute(frame40, None)

# # --- Match features ---
# bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
# matches = bf.match(des1, des2)
# matches = sorted(matches, key=lambda x: x.distance)

# # --- Compute homography if enough matches ---
# if len(matches) > 10:
#     src_pts = np.float32([kp1[m.queryIdx].pt for m in matches]).reshape(-1,1,2)
#     dst_pts = np.float32([kp2[m.trainIdx].pt for m in matches]).reshape(-1,1,2)
#     matrix, mask = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)

#     # Warp first frame to align with 40-min frame
#     aligned_first = cv2.warpPerspective(frame1, matrix, (frame40.shape[1], frame40.shape[0]))

#     # Now crop same ROI area from aligned first frame
#     x, y, w, h = 79, 60, 199, 168
#     test_crop = aligned_first[y:y+h, x:x+w]
#     test_crop = cv2.resize(test_crop, (ref.shape[1], ref.shape[0]))

#     # Compare
#     diff = cv2.absdiff(ref, test_crop)
#     gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
#     diff_percent = (np.sum(gray > 25) / gray.size) * 100

#     print(f"\n🔍 Pixel difference (aligned): {diff_percent:.2f}%")

#     # Show comparison
#     cv2.imshow("Reference ROI (40-min)", ref)
#     cv2.imshow("Aligned First Frame ROI", test_crop)
#     cv2.imshow("Difference", diff)
#     cv2.waitKey(0)
#     cv2.destroyAllWindows()
# else:
#     print("⚠ Not enough feature matches to align frames.")

import cv2

video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
ref_img_path = r"C:\Users\PMLS\OneDrive\Desktop\cv_trial_prj\roi-machine_area.jpg"

# ROI coordinates you measured
x, y, w, h = 79, 60, 199, 168

cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS)
frame_index = int(0 * 60 * fps)   # change 0 → any minute you want to inspect
cap.set(cv2.CAP_PROP_POS_FRAMES, frame_index)
ret, frame = cap.read()
cap.release()

frame = cv2.resize(frame, (480, 720))
crop = frame[y:y+h, x:x+w]

cv2.imshow("Full frame", frame)
cv2.imshow("Your ROI crop", crop)
cv2.imshow("Reference image", cv2.imread(ref_img_path))
cv2.waitKey(0)
cv2.destroyAllWindows()
