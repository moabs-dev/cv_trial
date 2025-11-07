# import cv2
# import numpy as np

# # --- Configuration ---
# video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"

# # ROI coordinates
# points = [(69, 62), (270, 45), (83, 243), (275, 237)]
# x_coords = [p[0] for p in points]
# y_coords = [p[1] for p in points]
# x_min, x_max = min(x_coords), max(x_coords)
# y_min, y_max = min(y_coords), max(y_coords)

# # Parameters
# FRAME_INTERVAL = 30             # check every 30 frames (~2 sec for 15 fps)
# CHANGE_THRESHOLD_RATIO = 0.02   # 2% of pixels changed = present
# DIFF_PIXEL_INTENSITY = 30       # pixel difference threshold

# # --- Open video ---
# cap = cv2.VideoCapture(video_path)
# if not cap.isOpened():
#     raise SystemExit("Error: could not open video")

# fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
# total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
# total_duration = total_frames / fps
# print(f"Video FPS: {fps:.2f}, Total frames: {total_frames}, Duration: {total_duration:.2f}s")

# # --- Initialize ---
# prev_gray = None
# frame_idx = 0
# absent_periods = []
# absent_start = None
# total_pixels = (x_max - x_min) * (y_max - y_min)

# def change_ratio(ref_gray, cur_gray):
#     diff = cv2.absdiff(ref_gray, cur_gray)
#     _, thresh = cv2.threshold(diff, DIFF_PIXEL_INTENSITY, 255, cv2.THRESH_BINARY)
#     changed = np.count_nonzero(thresh)
#     return changed / total_pixels

# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break
#     frame_idx += 1

#     # Process every 30th frame
#     if frame_idx % FRAME_INTERVAL == 0:
#         roi = frame[y_min:y_max, x_min:x_max]
#         gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

#         if prev_gray is not None:
#             ratio = change_ratio(prev_gray, gray)
#             current_time = frame_idx / fps

#             if ratio < CHANGE_THRESHOLD_RATIO:
#                 if absent_start is None:
#                     absent_start = current_time  # absence started
#             else:
#                 if absent_start is not None:
#                     # absence ended, save the time interval
#                     absent_periods.append((absent_start, current_time))
#                     absent_start = None
#         prev_gray = gray

# # If video ends while absent, close last interval
# if absent_start is not None:
#     absent_periods.append((absent_start, total_duration))

# cap.release()

# # --- Print results ---
# print("\nDetected absence intervals (in seconds):")
# if not absent_periods:
#     print("✅ No absence detected — employee present throughout.")
# else:
#     for s, e in absent_periods:
#         print(f"🚫 Absent from {s:.2f}s → {e:.2f}s  (Duration: {e - s:.2f}s)")

import cv2
import numpy as np
import time

# --- Configuration ---
video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"

# ROI coordinates (example)
points = [(69, 62), (270, 45), (83, 243), (275, 237)]
x_coords = [p[0] for p in points]
y_coords = [p[1] for p in points]
x_min, x_max = min(x_coords), max(x_coords)
y_min, y_max = min(y_coords), max(y_coords)

# Parameters
FRAME_INTERVAL = 30
CHANGE_THRESHOLD_RATIO = 0.02
DIFF_PIXEL_INTENSITY = 30

# --- Open video ---
cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
    raise SystemExit("Error: could not open video")

fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
total_duration = total_frames / fps
print(f"Video FPS: {fps:.2f}, Total frames: {total_frames}, Duration: {total_duration/60:.2f} minutes")

prev_gray = None
frame_idx = 0
absent_periods = []
absent_start = None
total_pixels = (x_max - x_min) * (y_max - y_min)

def change_ratio(ref_gray, cur_gray):
    diff = cv2.absdiff(ref_gray, cur_gray)
    _, thresh = cv2.threshold(diff, DIFF_PIXEL_INTENSITY, 255, cv2.THRESH_BINARY)
    changed = np.count_nonzero(thresh)
    return changed / total_pixels

start_time = time.time()

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame_idx += 1

    if frame_idx % FRAME_INTERVAL == 0:
        roi = frame[y_min:y_max, x_min:x_max]
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)

        if prev_gray is not None:
            ratio = change_ratio(prev_gray, gray)
            current_time = frame_idx / fps

            if ratio < CHANGE_THRESHOLD_RATIO:
                if absent_start is None:
                    absent_start = current_time
            else:
                if absent_start is not None:
                    absent_periods.append((absent_start, current_time))
                    absent_start = None
        prev_gray = gray

cap.release()

if absent_start is not None:
    absent_periods.append((absent_start, total_duration))

elapsed = time.time() - start_time
print(f"\n⚡ Processed entire {total_duration/60:.2f} min video in {elapsed:.2f} seconds!")

# --- Print results ---
print("\nDetected absence intervals (in seconds):")
if not absent_periods:
    print("✅ No absence detected — employee present throughout.")
else:
    for s, e in absent_periods:
        print(f"🚫 Absent from {s:.2f}s → {e:.2f}s  (Duration: {e - s:.2f}s)")
