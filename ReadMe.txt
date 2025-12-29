Finger Count Detection Project

This project detects a single hand using a webcam and counts the number of fingers raised in real time. It uses OpenCV for video capture, MediaPipe for hand landmark detection, and CVZone for easier hand tracking.

--------------------------------------------------

Features
- Real-time hand detection using webcam
- Counts raised fingers from 0 to 5
- FPS displayed on screen
- Works for one hand only

--------------------------------------------------

Technologies Used
- Python
- OpenCV
- MediaPipe
- CVZone
- NumPy

--------------------------------------------------

How the Project Works
1. Webcam captures live video
2. MediaPipe detects hand landmarks
3. Finger tip positions are compared with lower joints
4. Number of raised fingers is calculated
5. Finger count is displayed on the screen

--------------------------------------------------

Installation
Run the following command in Command Prompt:

pip install opencv-python mediapipe cvzone numpy

--------------------------------------------------

How to Run
1. Open the project folder
2. Run the Python file:

python finger_count.py

--------------------------------------------------

Controls
- Press Q to quit the application

--------------------------------------------------

Output
- Live webcam feed
- Finger count shown on screen
- FPS counter displayed

--------------------------------------------------
