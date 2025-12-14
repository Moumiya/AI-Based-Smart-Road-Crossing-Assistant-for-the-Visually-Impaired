import cv2

def initialize_camera(mobile_url):
    cap = cv2.VideoCapture(mobile_url)
    if not cap.isOpened():
        cap = cv2.VideoCapture(0)  # Switch to laptop webcam if mobile camera is not available
    return cap

def release_camera(cap):
    cap.release()