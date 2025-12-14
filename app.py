from flask import Flask, render_template, Response, jsonify
import cv2
import numpy as np
import pyttsx3
import time
import base64
from flask_socketio import SocketIO
import threading
import json

app = Flask(__name__)
socketio = SocketIO(app)

# Initialize TTS engine
engine = pyttsx3.init()
is_running = False
camera_thread = None

def speak(text):
    engine.say(text)
    engine.runAndWait()

class CameraThread(threading.Thread):
    def __init__(self):
        super().__init__()
        self.running = True

    def run(self):
        # Try to connect to mobile IP camera first
        mobile_url = "http://100.67.148.249:8080/video"
        cap = cv2.VideoCapture(mobile_url)

        # If mobile camera not available, switch to laptop webcam
        if not cap.isOpened():
            print("📱 Mobile camera not detected. Switching to laptop webcam...")
            cap = cv2.VideoCapture(0)

        speak("Smart Road Crossing Assistant started")

        while self.running:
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

            status = ""
            announcement = ""

            # Decision logic
            if red_pixels > green_pixels and red_pixels > 5000:
                status = "RED LIGHT - Please Wait"
                announcement = "Please wait, vehicles are moving"
                cv2.putText(frame, status, (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
                speak(announcement)
                time.sleep(2)
            elif green_pixels > red_pixels and green_pixels > 5000:
                status = "GREEN LIGHT - Safe to Cross"
                announcement = "It is safe to cross the road"
                cv2.putText(frame, status, (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
                speak(announcement)
                time.sleep(2)
            else:
                status = "No Signal Detected"
                cv2.putText(frame, status, (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

            # Convert frame to base64 for sending through WebSocket
            _, buffer = cv2.imencode('.jpg', frame)
            frame_base64 = base64.b64encode(buffer).decode('utf-8')

            # Send data through WebSocket
            socketio.emit('update', {
                'image': frame_base64,
                'status': status,
                'announcement': announcement
            })

        cap.release()

    def stop(self):
        self.running = False

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start', methods=['POST'])
def start_assistant():
    global is_running, camera_thread
    if not is_running:
        is_running = True
        camera_thread = CameraThread()
        camera_thread.start()
        return jsonify({'status': 'success', 'message': 'Assistant started'})
    return jsonify({'status': 'error', 'message': 'Assistant already running'})

@app.route('/stop', methods=['POST'])
def stop_assistant():
    global is_running, camera_thread
    if is_running and camera_thread:
        camera_thread.stop()
        camera_thread.join()
        is_running = False
        return jsonify({'status': 'success', 'message': 'Assistant stopped'})
    return jsonify({'status': 'error', 'message': 'Assistant not running'})

if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=8000, debug=True)