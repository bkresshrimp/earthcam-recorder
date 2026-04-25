# EarthCam Recorder

## Overview
EarthCam Recorder is a Python application designed to capture live video streams from EarthCam and save them locally. The application allows users to schedule recordings and manage video files efficiently.

## Features
- Capture live video from specified EarthCam URLs.
- Save recorded videos in a designated folder.
- Schedule recordings to start at specified intervals.
- Utility functions for fetching video URLs and formatting timestamps.

## Project Structure
```
earthcam-recorder
├── src
│   ├── main.py          # Entry point of the application
│   ├── recorder.py      # Video recording functionality
│   ├── scheduler.py     # Scheduling functionality
│   └── utils.py         # Utility functions
├── config
│   └── settings.json    # Configuration settings
├── videos
│   └── .gitkeep         # Keeps the videos directory tracked
├── logs
│   └── .gitkeep         # Keeps the logs directory tracked
├── requirements.txt      # Project dependencies
└── README.md            # Project documentation
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd earthcam-recorder
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Ensure command-line tools are available:
   ```
   python -m pip install streamlink
   ```
   `ffmpeg` must also be installed and available in `PATH`.

## Configuration
Edit the `config/settings.json` file to set the EarthCam video URL, recording duration, and output folder paths for videos and logs.

## Usage
1. Run the application:
   ```
   python src/main.py
   ```
2. Follow the prompts to start recording or schedule recordings.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.