import cv2
import numpy as np

def detect_emergency(video_path):
    """
    Detect emergency vehicles by looking for RED or BLUE flashing lights.
    Uses HSV color space filtering in OpenCV.
    Returns: True if emergency detected, False otherwise
    """
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        return False

    ret, frame = cap.read()
    cap.release()

    if not ret:
        return False

    # Convert frame from BGR to HSV color space
    # HSV is better than RGB for color detection
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # --- RED color range (ambulance, fire truck lights) ---
    # Red wraps around in HSV so we need TWO ranges
    red_lower1 = np.array([0, 120, 70])
    red_upper1 = np.array([10, 255, 255])
    red_lower2 = np.array([170, 120, 70])
    red_upper2 = np.array([180, 255, 255])

    # --- BLUE color range (police lights) ---
    blue_lower = np.array([100, 150, 70])
    blue_upper = np.array([130, 255, 255])

    # Create masks (white = matching color, black = not matching)
    mask_red1 = cv2.inRange(hsv, red_lower1, red_upper1)
    mask_red2 = cv2.inRange(hsv, red_lower2, red_upper2)
    mask_red = cv2.bitwise_or(mask_red1, mask_red2)
    mask_blue = cv2.inRange(hsv, blue_lower, blue_upper)

    # Count pixels that match
    red_pixels = cv2.countNonZero(mask_red)
    blue_pixels = cv2.countNonZero(mask_blue)

    # If more than 500 pixels match → emergency vehicle detected
    THRESHOLD = 500
    emergency = (red_pixels > THRESHOLD or blue_pixels > THRESHOLD)

    return emergency

def simulate_emergency(lane, force_emergency_lane=None):
    """
    For TESTING/DEMO purposes:
    If you set force_emergency_lane = 'A', Lane A always has emergency.
    Use this when you don't have an actual emergency vehicle video.
    """
    if force_emergency_lane is not None:
        return lane == force_emergency_lane
    return False