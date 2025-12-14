def detect_traffic_signals(frame):
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    red_lower1, red_upper1 = np.array([0, 100, 100]), np.array([10, 255, 255])
    red_lower2, red_upper2 = np.array([160, 100, 100]), np.array([180, 255, 255])
    green_lower, green_upper = np.array([40, 50, 50]), np.array([90, 255, 255])

    mask_red = cv2.inRange(hsv, red_lower1, red_upper1) | cv2.inRange(hsv, red_lower2, red_upper2)
    mask_green = cv2.inRange(hsv, green_lower, green_upper)

    red_pixels = cv2.countNonZero(mask_red)
    green_pixels = cv2.countNonZero(mask_green)

    return red_pixels, green_pixels

def analyze_signals(red_pixels, green_pixels):
    if red_pixels > green_pixels and red_pixels > 5000:
        return "RED LIGHT - Please Wait"
    elif green_pixels > red_pixels and green_pixels > 5000:
        return "GREEN LIGHT - Safe to Cross"
    else:
        return "No Signal Detected"