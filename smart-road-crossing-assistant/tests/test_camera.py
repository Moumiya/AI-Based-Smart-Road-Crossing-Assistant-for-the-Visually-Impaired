import unittest
from src.camera import Camera

class TestCamera(unittest.TestCase):

    def setUp(self):
        self.camera = Camera()

    def test_initialize_camera(self):
        self.assertIsNotNone(self.camera.initialize_camera(), "Camera should be initialized successfully")

    def test_get_frame(self):
        self.camera.initialize_camera()
        frame = self.camera.get_frame()
        self.assertIsNotNone(frame, "Frame should be captured successfully")

    def test_release_camera(self):
        self.camera.initialize_camera()
        self.camera.release_camera()
        self.assertIsNone(self.camera.cap, "Camera should be released successfully")

if __name__ == '__main__':
    unittest.main()