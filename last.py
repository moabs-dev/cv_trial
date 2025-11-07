# import cv2
# from skimage.metrics import structural_similarity as ssim
# import numpy as np

# # --- User-defined settings ---
# video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
# frame_number_to_check = 400
# compare_frame_number = 800   # second frame to compare, change if needed
# resize_width, resize_height = 720, 480  # keep consistent with your resized workflow

# # --- Step 1: Load the frame ---
# cap = cv2.VideoCapture(video_path)
# cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number_to_check)
# ret, frame = cap.read()
# if not ret:
#     raise RuntimeError(f"Could not read frame {frame_number_to_check}")
# frame_resized = cv2.resize(frame, (resize_width, resize_height))

# # --- Step 2: Ask user to select ROI ---
# print("\n🎯 Select ROI on the displayed frame — drag to select, press ENTER or SPACE to confirm.")
# roi = cv2.selectROI("Select ROI", frame_resized, fromCenter=False, showCrosshair=True)
# cv2.destroyWindow("Select ROI")

# x, y, w, h = map(int, roi)
# print(f"✅ ROI coordinates selected: x={x}, y={y}, w={w}, h={h}")

# # --- Step 3: Crop and save ROI image ---
# roi_img = frame_resized[y:y+h, x:x+w]
# roi_path = "roi_selected.jpg"
# cv2.imwrite(roi_path, roi_img)
# print(f"✅ ROI image saved as: {roi_path}")

# # --- Step 4: Load another frame to compare ---
# cap.set(cv2.CAP_PROP_POS_FRAMES, compare_frame_number)
# ret, frame2 = cap.read()
# cap.release()
# if not ret:
#     raise RuntimeError(f"Could not read frame {compare_frame_number}")
# frame2_resized = cv2.resize(frame2, (resize_width, resize_height))
# cropped_compare = frame2_resized[y:y+h, x:x+w]

# # --- Step 5: Visualize the ROI area on both frames ---
# debug1 = frame_resized.copy()
# debug2 = frame2_resized.copy()
# cv2.rectangle(debug1, (x, y), (x+w, y+h), (0, 255, 0), 2)
# cv2.rectangle(debug2, (x, y), (x+w, y+h), (0, 255, 0), 2)
# cv2.imshow("Frame 1 with ROI", debug1)
# cv2.imshow("Frame 2 with ROI", debug2)
# cv2.waitKey(1000)  # show briefly

# # --- Step 6: SSIM comparison ---
# roi_gray = cv2.cvtColor(roi_img, cv2.COLOR_BGR2GRAY)
# compare_gray = cv2.cvtColor(cropped_compare, cv2.COLOR_BGR2GRAY)
# roi_gray = cv2.resize(roi_gray, (compare_gray.shape[1], compare_gray.shape[0]))

# score, diff = ssim(roi_gray, compare_gray, full=True)
# diff = (diff * 255).astype("uint8")

# print(f"\n📊 SSIM similarity score: {score:.4f}")
# if score > 0.98:
#     print("✅ Almost identical — same area alignment is correct.")
# elif score > 0.9:
#     print("⚠️ Slight difference — alignment close but check ROI edges.")
# else:
#     print("❌ Significant difference — likely wrong area or scaling mismatch.")

# # --- Step 7: Show comparison visually ---
# cv2.imshow("ROI (from frame 400)", roi_img)
# cv2.imshow("Cropped Compare Frame", cropped_compare)
# cv2.imshow("Difference Map", diff)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# import cv2
# import numpy as np
# import os

# VIDEO_PATH = "your_video.mp4"
# ROI_SAVE_PATH = "roi/machine_area_40min.jpg"
# DIFF_THRESHOLD = 0.02  # 2%
# FRAME_INTERVAL = 30  # compare every 30th frame (~2 sec for 15fps)

# os.makedirs("roi", exist_ok=True)

# def get_frame_at_minute(video_path, minute):
#     cap = cv2.VideoCapture(video_path)
#     fps = cap.get(cv2.CAP_PROP_FPS)
#     target_frame = int(minute * 60 * fps)
#     cap.set(cv2.CAP_PROP_POS_FRAMES, target_frame)
#     ret, frame = cap.read()
#     cap.release()
#     return frame if ret else None

# def pick_roi_from_frame(frame):
#     clone = frame.copy()
#     roi = cv2.selectROI("Select ROI (Machine Area)", clone, showCrosshair=True)
#     cv2.destroyAllWindows()
#     x, y, w, h = map(int, roi)
#     roi_img = frame[y:y+h, x:x+w]
#     cv2.imwrite(ROI_SAVE_PATH, roi_img)
#     print(f"✅ Saved ROI to: {ROI_SAVE_PATH}")
#     print(f"Coordinates (x, y, w, h): {x}, {y}, {w}, {h}")
#     return (x, y, w, h), roi_img

# def compare_frames(roi_ref, roi_curr):
#     # Ensure same size
#     roi_curr = cv2.resize(roi_curr, (roi_ref.shape[1], roi_ref.shape[0]))
#     diff = cv2.absdiff(roi_ref, roi_curr)
#     gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
#     _, thresh = cv2.threshold(gray, 30, 255, cv2.THRESH_BINARY)
#     changed_pixels = np.sum(thresh > 0)
#     total_pixels = thresh.size
#     diff_ratio = changed_pixels / total_pixels
#     return diff_ratio

# def main():
#     # Step 1: Get 40th minute frame
#     frame_40min = get_frame_at_minute(VIDEO_PATH, 40)
#     if frame_40min is None:
#         print("❌ Could not extract 40th minute frame.")
#         return

#     # Step 2: Let user select ROI
#     (x, y, w, h), roi_ref = pick_roi_from_frame(frame_40min)

#     # Step 3: Compare every 30th frame with reference ROI
#     cap = cv2.VideoCapture(VIDEO_PATH)
#     fps = cap.get(cv2.CAP_PROP_FPS)
#     total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
#     frame_no = 0

#     print("\n🔍 Starting comparison...\n")
#     while True:
#         ret, frame = cap.read()
#         frame=cv2.resize(frame,(720,480))
#         if not ret:
#             break
#         if frame_no % FRAME_INTERVAL == 0:
#             roi_curr = frame[y:y+h, x:x+w]
#             diff_ratio = compare_frames(roi_ref, roi_curr)
#             if diff_ratio > DIFF_THRESHOLD:
#                 print(f"Frame {frame_no}: Difference {diff_ratio*100:.2f}% → Employee present ✅")
#             else:
#                 print(f"Frame {frame_no}: Difference {diff_ratio*100:.2f}% → Area empty ❌")
#         frame_no += 1

#     cap.release()
#     print("\n✅ Done comparing all frames.")

# if __name__ == "__main__":
#     main()

# import cv2

# video = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
# cap = cv2.VideoCapture(video)
# fps = cap.get(cv2.CAP_PROP_FPS)
# frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
# duration = frames / fps / 60  # in minutes
# cap.release()

# print(f"FPS: {fps}")
# print(f"Total Frames: {frames}")
# print(f"Video Duration: {duration:.2f} minutes")



# import cv2
# import numpy as np
# import os
# import csv
# from datetime import datetime

# # ----------------- CONFIG -----------------
# VIDEO_PATH = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
# RESIZE_WH = (720, 480)        # (width, height) — use the same size you used for ROI picker
# REFERENCE_MIN = 40            # take reference frame at 40 minutes
# FRAME_INTERVAL = 30           # sample every N frames (~2s for 15 FPS)
# PRESENCE_THRESHOLD = 0.02     # if changed_pixel_ratio >= this => employee present
# DIFF_INTENSITY = 30           # pixel intensity diff considered changed
# CONSECUTIVE_FOR_ABSENCE = 1   # how many consecutive low samples needed to start absence (1 => ~2s)
# # debug settings
# SAVE_DEBUG_SAMPLES = True
# DEBUG_DIR = "debug_samples"
# MAX_SAVED = 100               # max saved images total

# os.makedirs(DEBUG_DIR, exist_ok=True)
# # ------------------------------------------

# def save_debug(sample_img, tag, frame_idx, diff_ratio):
#     """Save a small debug image with overlay text."""
#     fname = f"{tag}_f{frame_idx}_d{diff_ratio:.3f}.jpg"
#     path = os.path.join(DEBUG_DIR, fname)
#     # annotate
#     out = sample_img.copy()
#     cv2.putText(out, f"{tag} f{frame_idx} d={diff_ratio:.3f}", (10,20),
#                 cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 1, cv2.LINE_AA)
#     cv2.imwrite(path, out)
#     return path

# def main():
#     cap = cv2.VideoCapture(VIDEO_PATH)
#     if not cap.isOpened():
#         raise SystemExit("❌ Could not open video. Check VIDEO_PATH.")

#     fps = cap.get(cv2.CAP_PROP_FPS) or 15.0
#     total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
#     duration_min = (total_frames / fps) / 60.0
#     print(f"Video FPS: {fps:.3f}, frames: {total_frames}, duration: {duration_min:.2f} min")

#     # --- 1) grab reference frame at 40th minute ---
#     ref_frame_index = int(REFERENCE_MIN * 60 * fps)
#     if ref_frame_index >= total_frames:
#         raise SystemExit(f"Reference frame {ref_frame_index} exceeds total frames {total_frames}")

#     cap.set(cv2.CAP_PROP_POS_FRAMES, ref_frame_index)
#     ok, ref_frame = cap.read()
#     if not ok or ref_frame is None:
#         raise SystemExit("❌ Could not read reference frame at 40 minutes.")
#     ref_frame = cv2.resize(ref_frame, RESIZE_WH)
#     print(f"Reference frame grabbed at index {ref_frame_index} (minute {REFERENCE_MIN}) and resized to {RESIZE_WH}")

#     # --- 2) ask user to pick ROI on reference frame ---
#     print("Please select ROI on the 40-minute frame (drag & press ENTER/SPACE).")
#     x,y,w,h = cv2.selectROI("Select ROI (40min)", ref_frame, fromCenter=False, showCrosshair=True)
#     cv2.destroyAllWindows()
#     x,y,w,h = int(x), int(y), int(w), int(h)
#     print(f"ROI selected: x={x} y={y} w={w} h={h}")
#     roi_ref = ref_frame[y:y+h, x:x+w]
#     roi_ref_gray = cv2.cvtColor(roi_ref, cv2.COLOR_BGR2GRAY)
#     # apply a small blur to reduce high-frequency noise
#     roi_ref_gray = cv2.medianBlur(roi_ref_gray, 3)

#     # Save the reference ROI for inspection
#     ref_roi_path = os.path.join(DEBUG_DIR, "roi_reference.jpg")
#     cv2.imwrite(ref_roi_path, roi_ref)

#     # --- 3) reset capture and prepare scanning from start ---
#     cap.release()
#     cap = cv2.VideoCapture(VIDEO_PATH)
#     cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

#     frame_idx = 0
#     absent_periods = []
#     is_absent = False
#     absence_start = None
#     consecutive_low = 0
#     saved_count = 0

#     # CSV log for per-sample diffs
#     csv_path = os.path.join(DEBUG_DIR, "diff_log.csv")
#     with open(csv_path, "w", newline="") as csvfile:
#         csvw = csv.writer(csvfile)
#         csvw.writerow(["frame_idx", "time_s", "time_min", "diff_ratio"])

#         while True:
#             ok, frame = cap.read()
#             if not ok:
#                 break

#             if frame_idx % FRAME_INTERVAL == 0:
#                 # resize frame same as ref
#                 frame_resized = cv2.resize(frame, RESIZE_WH)
#                 roi_cur = frame_resized[y:y+h, x:x+w]

#                 # if roi_cur smaller (edge), skip
#                 if roi_cur.shape[0] == 0 or roi_cur.shape[1] == 0:
#                     print(f"⚠ ROI outside frame at frame {frame_idx}, skipping")
#                     frame_idx += 1
#                     continue

#                 gray_cur = cv2.cvtColor(roi_cur, cv2.COLOR_BGR2GRAY)
#                 gray_cur = cv2.medianBlur(gray_cur, 3)

#                 # compute absolute diff and threshold by intensity
#                 diff = cv2.absdiff(roi_ref_gray, gray_cur)
#                 _, diff_thresh = cv2.threshold(diff, DIFF_INTENSITY, 255, cv2.THRESH_BINARY)

#                 # morphology to remove speckles
#                 kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3,3))
#                 diff_clean = cv2.morphologyEx(diff_thresh, cv2.MORPH_OPEN, kernel)

#                 changed = np.count_nonzero(diff_clean)
#                 total = diff_clean.size
#                 diff_ratio = changed / total  # fraction [0,1]

#                 time_s = frame_idx / fps
#                 time_min = time_s / 60.0
#                 csvw.writerow([frame_idx, f"{time_s:.2f}", f"{time_min:.4f}", f"{diff_ratio:.6f}"])

#                 # debug saving a few samples
#                 if SAVE_DEBUG_SAMPLES and saved_count < MAX_SAVED:
#                     if diff_ratio < PRESENCE_THRESHOLD or diff_ratio > (PRESENCE_THRESHOLD + 0.05):
#                         # save annotated sample
#                         tag = "ABS" if diff_ratio < PRESENCE_THRESHOLD else "PRES"
#                         debug_roi = roi_cur.copy()
#                         cv2.putText(debug_roi, f"{tag} f{frame_idx} d={diff_ratio:.4f}", (5,15),
#                                     cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255,255,255), 1, cv2.LINE_AA)
#                         save_debug(debug_roi, tag, frame_idx, diff_ratio)
#                         saved_count += 1

#                 # decide absent/present using consecutive rule
#                 if diff_ratio < PRESENCE_THRESHOLD:
#                     consecutive_low += 1
#                 else:
#                     consecutive_low = 0

#                 # If we have required consecutive lows -> mark absent
#                 if consecutive_low >= CONSECUTIVE_FOR_ABSENCE and not is_absent:
#                     is_absent = True
#                     absence_start = time_min
#                     print(f"[{time_min:.2f} min] → ABSENCE START (frame {frame_idx}) diff={diff_ratio:.4f}")

#                 # If we were absent and now diff_ratio >= threshold -> end absence
#                 if is_absent and diff_ratio >= PRESENCE_THRESHOLD:
#                     is_absent = False
#                     absence_end = time_min
#                     absent_periods.append((absence_start, absence_end))
#                     print(f"[{time_min:.2f} min] → ABSENCE END (frame {frame_idx}) diff={diff_ratio:.4f}")
#                     absence_start = None

#             frame_idx += 1

#     # End of video: close open absence
#     if is_absent:
#         end_min = (frame_idx / fps) / 60.0
#         absent_periods.append((absence_start, end_min))
#         print(f"[{end_min:.2f} min] → ABSENCE END (video end)")

#     cap.release()
#     print("\nDone scanning. Summary of detected absent periods:")
#     if absent_periods:
#         for i,(s,e) in enumerate(absent_periods,1):
#             print(f" {i}. {s:.2f} min → {e:.2f} min  (duration {(e-s):.2f} min)")
#     else:
#         print(" ✅ No absent periods detected.")

#     print(f"\nDebug samples + logs saved to folder: {os.path.abspath(DEBUG_DIR)}")
#     print(f"Open {csv_path} to inspect per-sample diff ratios and timestamps.")

# if __name__ == "__main__":
#     main()


import cv2
import numpy as np
import os
import csv

# ---------------- CONFIG ----------------
VIDEO_PATH = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
RESIZE_WH = (720, 480)           # resize to landscape first
REFERENCE_MIN = 40               # reference frame minute
FRAME_INTERVAL = 30              # ~2s for 15 fps
PRESENCE_THRESHOLD = 0.02        # 2% pixel difference means present
DIFF_INTENSITY = 30              # diff threshold for intensity
CONSECUTIVE_FOR_ABSENCE = 1      # consecutive low samples to confirm absence
IGNORE_SHORT_ABSENCES_MIN = 0.25 # ignore absences shorter than 15 seconds
SAVE_DEBUG_SAMPLES = True
DEBUG_DIR = "debug_samples"
MAX_SAVED = 100
# ----------------------------------------

os.makedirs(DEBUG_DIR, exist_ok=True)

def save_debug(img, tag, frame_idx, diff_ratio):
    name = f"{tag}_f{frame_idx}_d{diff_ratio:.3f}.jpg"
    path = os.path.join(DEBUG_DIR, name)
    out = img.copy()
    cv2.putText(out, f"{tag} f{frame_idx} d={diff_ratio:.3f}", (10,20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 1)
    cv2.imwrite(path, out)

def format_time(mins):
    m = int(mins)
    s = int((mins - m) * 60)
    return f"{m:02d} min {s:02d} sec"


def main():
    cap = cv2.VideoCapture(VIDEO_PATH)
    if not cap.isOpened():
        raise SystemExit("❌ Could not open video file.")

    fps = cap.get(cv2.CAP_PROP_FPS) or 15.0
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration_min = (total_frames / fps) / 60
    print(f"Video FPS: {fps:.3f}, frames: {total_frames}, duration: {duration_min:.2f} min")

    # --- 1️⃣ Get the 40-min reference frame ---
    ref_frame_idx = int(REFERENCE_MIN * 60 * fps)
    if ref_frame_idx >= total_frames:
        raise SystemExit(f"Reference frame {ref_frame_idx} exceeds total frames {total_frames}")

    cap.set(cv2.CAP_PROP_POS_FRAMES, ref_frame_idx)
    ok, frame = cap.read()
    if not ok or frame is None:
        raise SystemExit("❌ Could not extract 40th minute frame.")

    # Resize first (landscaping)
    ref_frame = cv2.resize(frame, RESIZE_WH)
    print(f"Reference frame grabbed at index {ref_frame_idx} (minute {REFERENCE_MIN}) and resized to {RESIZE_WH}")

    # --- 2️⃣ ROI selection ---
    # print("Please select ROI on 40-minute frame (drag & press ENTER/SPACE).")
    # x, y, w, h = cv2.selectROI("ROI (40-min)", ref_frame, fromCenter=False, showCrosshair=True)
    # cv2.destroyAllWindows() #ROI selected: x=118 y=135 w=299 h=249
    # x, y, w, h = int(x), int(y), int(w), int(h)
    # print(f"ROI selected: x={x}, y={y}, w={w}, h={h}")
    x, y, w, h = int(118), int(135), int(299), int(249)

    roi_ref = ref_frame[y:y+h, x:x+w]
    roi_ref_gray = cv2.cvtColor(roi_ref, cv2.COLOR_BGR2GRAY)
    roi_ref_gray = cv2.medianBlur(roi_ref_gray, 3)
    cv2.imwrite(os.path.join(DEBUG_DIR, "roi_reference.jpg"), roi_ref)

    # --- 3️⃣ Restart video to scan from start ---
    cap.release()
    cap = cv2.VideoCapture(VIDEO_PATH)
    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    frame_idx = 0
    is_absent = False
    absence_start = None
    absent_periods = []
    saved_count = 0
    consecutive_low = 0

    csv_path = os.path.join(DEBUG_DIR, "diff_log.csv")
    with open(csv_path, "w", newline="") as f:
        csvw = csv.writer(f)
        csvw.writerow(["frame_idx", "time_min", "diff_ratio"])

        while True:
            ok, frame = cap.read()
            if not ok:
                break

            if frame_idx % FRAME_INTERVAL == 0:
                frame_resized = cv2.resize(frame, RESIZE_WH)
                roi_cur = frame_resized[y:y+h, x:x+w]

                if roi_cur.shape[0] == 0 or roi_cur.shape[1] == 0:
                    frame_idx += 1
                    continue

                gray_cur = cv2.cvtColor(roi_cur, cv2.COLOR_BGR2GRAY)
                gray_cur = cv2.medianBlur(gray_cur, 3)

                diff = cv2.absdiff(roi_ref_gray, gray_cur)
                _, diff_bin = cv2.threshold(diff, DIFF_INTENSITY, 255, cv2.THRESH_BINARY)
                diff_bin = cv2.morphologyEx(diff_bin, cv2.MORPH_OPEN,
                                            cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3,3)))

                diff_ratio = np.count_nonzero(diff_bin) / diff_bin.size
                time_min = (frame_idx / fps) / 60
                csvw.writerow([frame_idx, f"{time_min:.3f}", f"{diff_ratio:.5f}"])

                # debug sample
                if SAVE_DEBUG_SAMPLES and saved_count < MAX_SAVED:
                    if diff_ratio < PRESENCE_THRESHOLD or diff_ratio > PRESENCE_THRESHOLD + 0.05:
                        tag = "ABS" if diff_ratio < PRESENCE_THRESHOLD else "PRES"
                        save_debug(roi_cur, tag, frame_idx, diff_ratio)
                        saved_count += 1

                # check presence/absence
                if diff_ratio < PRESENCE_THRESHOLD:
                    consecutive_low += 1
                else:
                    consecutive_low = 0

                if consecutive_low >= CONSECUTIVE_FOR_ABSENCE and not is_absent:
                    is_absent = True
                    absence_start = time_min
                    print(f"[{time_min:.2f} min] → ABSENCE START (frame {frame_idx}) diff={diff_ratio:.4f}")

                if is_absent and diff_ratio >= PRESENCE_THRESHOLD:
                    is_absent = False
                    absence_end = time_min
                    duration = absence_end - absence_start
                    if duration >= IGNORE_SHORT_ABSENCES_MIN:
                        absent_periods.append((absence_start, absence_end))
                        print(f"[{time_min:.2f} min] → ABSENCE END (frame {frame_idx}) diff={diff_ratio:.4f}")
                    absence_start = None

            frame_idx += 1

    # handle last open absence
    if is_absent:
        absence_end = (frame_idx / fps) / 60
        duration = absence_end - absence_start
        if duration >= IGNORE_SHORT_ABSENCES_MIN:
            absent_periods.append((absence_start, absence_end))
        print(f"[{absence_end:.2f} min] → ABSENCE END (video end)")

    cap.release()

    # --- 4️⃣ Final summary ---
    print("\nSummary of detected absence periods (>15s only):")
    if not absent_periods:
        print("✅ Employee was present throughout.")
    else:
        for i, (s, e) in enumerate(absent_periods, 1):
            start_fmt = format_time(s)
            end_fmt = format_time(e)
            dur_min = e - s
            dur_m = int(dur_min)
            dur_s = int((dur_min - dur_m) * 60)
            print(f"{i}. {start_fmt} → {end_fmt}  (duration {dur_m:02d} min {dur_s:02d} sec)")


    print(f"\nLogs saved to: {os.path.abspath(csv_path)}")

if __name__ == "__main__":
    main()
