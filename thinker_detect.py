# # save as pick_roi.py and run: python pick_roi.py
# import cv2
# import tkinter as tk
# from tkinter import filedialog
# from PIL import Image, ImageTk
# import numpy as np
# import os

# IMG_PATH = r"C:\Users\PMLS\OneDrive\Desktop\cv_trial_prj\frame_40min_resized.jpg" # must exist in working dir
# OUT_DIR = "roi"
# OUT_FILE = os.path.join(OUT_DIR, "machine_area_from_picker.jpg")
# os.makedirs(OUT_DIR, exist_ok=True)

# # Load image with OpenCV, convert to RGB for Tkinter
# img_bgr = cv2.imread(IMG_PATH)
# if img_bgr is None:
#     print("Error: cannot find", IMG_PATH)
#     raise SystemExit

# img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)
# h, w = img_rgb.shape[:2]

# root = tk.Tk()
# root.title("Click two points: top-left and bottom-right (or drag). Close window when done.")

# canvas = tk.Canvas(root, width=w, height=h)
# canvas.pack()

# tk_img = ImageTk.PhotoImage(Image.fromarray(img_rgb))
# canvas.create_image(0, 0, anchor="nw", image=tk_img)

# coords = []
# rect = None

# def on_click(event):
#     global rect
#     x, y = event.x, event.y
#     coords.append((x, y))
#     # draw small dot
#     r = 3
#     canvas.create_oval(x-r, y-r, x+r, y+r, fill='red')
#     if len(coords) == 2:
#         x1, y1 = coords[0]; x2, y2 = coords[1]
#         x_min, y_min = min(x1,x2), min(y1,y2)
#         x_max, y_max = max(x1,x2), max(y1,y2)
#         rect = canvas.create_rectangle(x_min, y_min, x_max, y_max, outline='cyan', width=2)

# def on_key(e):
#     # press 's' to save ROI, 'c' to clear selection
#     global coords, rect
#     if e.char == 's':
#         if len(coords) < 2:
#             print("Select two points first.")
#             return
#         x1, y1 = coords[0]; x2, y2 = coords[1]
#         x_min, y_min = min(x1,x2), min(y1,y2)
#         x_max, y_max = max(x1,x2), max(y1,y2)
#         crop = img_bgr[y_min:y_max, x_min:x_max]
#         cv2.imwrite(OUT_FILE, crop)
#         print("Saved ROI to:", OUT_FILE)
#         print("Coordinates (x,y,w,h):", x_min, y_min, x_max-x_min, y_max-y_min)
#         root.destroy()
#     elif e.char == 'c':
#         coords = []
#         if rect:
#             canvas.delete(rect)
#         canvas.delete("all")
#         canvas.create_image(0, 0, anchor="nw", image=tk_img)

# canvas.bind("<Button-1>", on_click)
# root.bind("<Key>", on_key)

# print("Instructions:\n - Left-click top-left and bottom-right of ROI (order doesn't matter).\n - Press 's' to save ROI and close.\n - Press 'c' to clear selection and restart.\n")
# root.mainloop()

# import cv2
# from skimage.metrics import structural_similarity as ssim
# import numpy as np

# # --- User paths ---
# roi_path = "roi/machine_area_from_picker.jpg"
# video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"    # change if your video name is different
# frame_to_check = 400          # example: check frame number 500
# resize_width = 610            # same width as your resized frame
# resize_height = 310           # same height as your resized frame
# (x, y, w, h) = (102, 100, 202, 147)


# # --- Load ROI ---
# roi_img = cv2.imread(roi_path)
# if roi_img is None:
#     raise FileNotFoundError(f"ROI image not found: {roi_path}")

# # --- Capture video ---
# cap = cv2.VideoCapture(video_path)
# cap.set(cv2.CAP_PROP_POS_FRAMES, frame_to_check)
# ret, frame = cap.read()
# cap.release()

# if not ret:
#     raise RuntimeError(f"Could not read frame {frame_to_check} from {video_path}")

# # --- Resize frame to same dimensions as used for ROI selection ---
# frame_resized = cv2.resize(frame, ((resize_width, resize_height)))

# # --- Crop the same ROI region ---
# cropped_frame = frame_resized[y:y+h, x:x+w]

# # --- Convert both to grayscale for SSIM comparison ---
# roi_gray = cv2.cvtColor(roi_img, cv2.COLOR_BGR2GRAY)
# frame_gray = cv2.cvtColor(cropped_frame, cv2.COLOR_BGR2GRAY)

# # --- Compute SSIM (Structural Similarity) ---
# score, diff = ssim(roi_gray, frame_gray, full=True)
# print(f"SSIM score = {score:.4f}")

# # --- Show comparison visually ---
# diff = (diff * 255).astype("uint8")
# cv2.imshow("ROI", roi_img)
# cv2.imshow("Cropped Frame", cropped_frame)
# cv2.imshow("Difference Map", diff)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

import cv2
from skimage.metrics import structural_similarity as ssim

roi_path = "roi/machine_area_from_picker.jpg"
video_path = r"C:\Users\PMLS\Downloads\30-10-2025 9AM - 10AM.mp4"
frame_to_check = 400
resize_width, resize_height = 720, 480  # must match your ROI creation step
x, y, w, h = 74, 70, 202, 147

# --- Load ROI ---
roi_img = cv2.imread(roi_path)
if roi_img is None:
    raise FileNotFoundError(f"ROI image not found: {roi_path}")

# --- Capture frame ---
cap = cv2.VideoCapture(video_path)
cap.set(cv2.CAP_PROP_POS_FRAMES, frame_to_check)
ret, frame = cap.read()
cap.release()
if not ret:
    raise RuntimeError(f"Could not read frame {frame_to_check}")

# --- Resize to match ROI setup ---
frame_resized = cv2.resize(frame, (resize_width, resize_height))

# --- Debug view (see ROI box on full frame) ---
frame_debug = frame_resized.copy()
cv2.rectangle(frame_debug, (x, y), (x+w, y+h), (0, 255, 0), 2)
cv2.imshow("Debug ROI on Frame", frame_debug)

# --- Crop ---
cropped_frame = frame_resized[y:y+h, x:x+w]

# --- Grayscale + resize ROI to match crop ---
roi_gray = cv2.cvtColor(roi_img, cv2.COLOR_BGR2GRAY)
frame_gray = cv2.cvtColor(cropped_frame, cv2.COLOR_BGR2GRAY)
roi_gray = cv2.resize(roi_gray, (frame_gray.shape[1], frame_gray.shape[0]))

# --- Compare ---
score, diff = ssim(roi_gray, frame_gray, full=True)
print(f"SSIM score = {score:.4f}")

diff = (diff * 255).astype("uint8")
cv2.imshow("ROI", roi_img)
cv2.imshow("Cropped Frame", cropped_frame)
cv2.imshow("Difference Map", diff)
cv2.waitKey(0)
cv2.destroyAllWindows()
