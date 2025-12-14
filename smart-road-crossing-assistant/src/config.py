import os

# Configuration settings for the Smart Road Crossing Assistant

# Camera URLs
MOBILE_CAMERA_URL = "http://100.67.148.249:8080/video"  # Change this to your mobile camera's IP
LAPTOP_CAMERA_INDEX = 0  # Default index for laptop webcam

# Signal detection thresholds
RED_SIGNAL_THRESHOLD = 5000  # Minimum red pixels to detect red signal
GREEN_SIGNAL_THRESHOLD = 5000  # Minimum green pixels to detect green signal

# Text-to-Speech settings
TTS_VOICE_RATE = 150  # Speech rate
TTS_VOLUME = 1.0  # Volume level (0.0 to 1.0)

# Other configurations
FRAME_WIDTH = 640  # Width of the video frame
FRAME_HEIGHT = 480  # Height of the video frame

# Ensure the configuration is loaded correctly
def validate_config():
    assert os.environ.get("MOBILE_CAMERA_URL") is not None, "Mobile camera URL must be set"
    assert RED_SIGNAL_THRESHOLD > 0, "Red signal threshold must be positive"
    assert GREEN_SIGNAL_THRESHOLD > 0, "Green signal threshold must be positive"