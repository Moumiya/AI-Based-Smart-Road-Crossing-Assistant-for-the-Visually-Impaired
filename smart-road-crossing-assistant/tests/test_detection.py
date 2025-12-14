import unittest
from src.detection import detect_signals

class TestSignalDetection(unittest.TestCase):

    def test_red_signal_detection(self):
        # Simulate a frame with a red signal
        frame_with_red = ...  # Add code to create or load a test frame with a red signal
        result = detect_signals(frame_with_red)
        self.assertTrue(result['red'], "Red signal should be detected")

    def test_green_signal_detection(self):
        # Simulate a frame with a green signal
        frame_with_green = ...  # Add code to create or load a test frame with a green signal
        result = detect_signals(frame_with_green)
        self.assertTrue(result['green'], "Green signal should be detected")

    def test_no_signal_detection(self):
        # Simulate a frame with no signals
        frame_without_signals = ...  # Add code to create or load a test frame with no signals
        result = detect_signals(frame_without_signals)
        self.assertFalse(result['red'], "No red signal should be detected")
        self.assertFalse(result['green'], "No green signal should be detected")

if __name__ == '__main__':
    unittest.main()