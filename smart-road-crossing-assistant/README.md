# Smart Road Crossing Assistant

## Overview
The Smart Road Crossing Assistant is an application designed to enhance pedestrian safety at road crossings by utilizing computer vision and text-to-speech technology. The application captures video from a mobile IP camera or a laptop webcam, processes the frames to detect traffic signals, and communicates the status to users.

## Features
- Real-time detection of red and green traffic signals.
- Text-to-speech notifications for pedestrians.
- Support for both mobile IP cameras and laptop webcams.

## Project Structure
```
smart-road-crossing-assistant
├── src
│   ├── smart_crossing.py       # Main application file
│   ├── camera.py               # Camera management
│   ├── detection.py            # Signal detection logic
│   ├── tts.py                  # Text-to-speech functionality
│   ├── config.py               # Configuration settings
│   └── __init__.py             # Package initialization
├── tests
│   ├── test_detection.py       # Unit tests for detection
│   └── test_camera.py          # Unit tests for camera management
├── docs
│   └── architecture.md         # Application architecture documentation
├── requirements.txt            # Project dependencies
├── setup.py                    # Packaging information
├── .gitignore                  # Version control exclusions
└── README.md                   # Project documentation
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd smart-road-crossing-assistant
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
To run the Smart Road Crossing Assistant, execute the following command:
```
python src/smart_crossing.py
```
Ensure that your camera is connected and accessible.

## Contribution
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.