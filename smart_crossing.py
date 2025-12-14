import cv2
import numpy as np
import pyttsx3
import time

# Initialize TTS engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Try to connect to mobile IP camera first
mobile_url = "http://100.67.148.249:8080/video"  # Change IP to your phone’s IP Webcam URL
cap = cv2.VideoCapture(mobile_url)

# If mobile camera not available, switch to laptop webcam
if not cap.isOpened():
    print("📱 Mobile camera not detected. Switching to laptop webcam...")
    cap = cv2.VideoCapture(0)

speak("Smart Road Crossing Assistant started")

while True:
    ret, frame = cap.read()
    if not ret:
        print("⚠️ Frame not captured. Check your camera connection.")
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Red and Green color ranges
    red_lower1, red_upper1 = np.array([0,100,100]), np.array([10,255,255])
    red_lower2, red_upper2 = np.array([160,100,100]), np.array([180,255,255])
    green_lower, green_upper = np.array([40,50,50]), np.array([90,255,255])

    # Create masks
    mask_red = cv2.inRange(hsv, red_lower1, red_upper1) | cv2.inRange(hsv, red_lower2, red_upper2)
    mask_green = cv2.inRange(hsv, green_lower, green_upper)

    # Count detected pixels
    red_pixels = cv2.countNonZero(mask_red)
    green_pixels = cv2.countNonZero(mask_green)

    # Decision logic
    if red_pixels > green_pixels and red_pixels > 5000:
        cv2.putText(frame, "RED LIGHT - Please Wait", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
        speak("Please wait, vehicles are moving")
        time.sleep(2)
    elif green_pixels > red_pixels and green_pixels > 5000:
        cv2.putText(frame, "GREEN LIGHT - Safe to Cross", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        speak("It is safe to cross the road")
        time.sleep(2)
    else:
        cv2.putText(frame, "No Signal Detected", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow("Smart Road Crossing Assistant", frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
