from ultralytics import YOLO
import cv2

# Load YOLO model once when this file is imported
# yolov8n.pt = nano model (smallest/fastest, good for beginners)
# It downloads automatically the first time (~6MB)
model = YOLO('yolov8n.pt')

# YOLO class IDs for vehicles
# 2 = car, 3 = motorcycle, 5 = bus, 7 = truck
VEHICLE_CLASSES = [2, 3, 5, 7]

def count_vehicles(video_path):
    """
    Read one frame from the video and count vehicles using YOLO.
    Returns: integer count of vehicles detected
    """
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print(f"⚠️  Warning: Could not open video: {video_path}")
        return 0

    ret, frame = cap.read()  # Read first frame
    cap.release()

    if not ret:
        print(f"⚠️  Warning: Could not read frame from: {video_path}")
        return 0

    # Run YOLO detection on the frame
    results = model(frame, verbose=False)  # verbose=False = no spam in terminal

    count = 0
    for box in results[0].boxes:
        class_id = int(box.cls[0])
        if class_id in VEHICLE_CLASSES:
            count += 1

    return count

def count_vehicles_with_frame(video_path):
    """
    Same as count_vehicles but ALSO returns the annotated frame.
    Useful for showing detection boxes in the simulation.
    Returns: (count, annotated_frame) or (0, None)
    """
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        return 0, None

    ret, frame = cap.read()
    cap.release()

    if not ret:
        return 0, None

    results = model(frame, verbose=False)

    count = 0
    for box in results[0].boxes:
        class_id = int(box.cls[0])
        if class_id in VEHICLE_CLASSES:
            count += 1

    # Get frame with bounding boxes drawn on it
    annotated_frame = results[0].plot()
    return count, annotated_frame