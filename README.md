# Crowd People Counter using YOLOv8

## 📌 Project Overview

This project detects and counts the number of people in a crowd using
YOLOv8 object detection model. It works on images, videos, and real-time
webcam feed to provide accurate crowd detection and counting.

## 🚀 Features

-   Real-time crowd detection
-   People counting in images
-   Video crowd detection
-   Webcam live detection
-   Bounding box visualization
-   Fast and accurate detection
-   Easy to use and setup

## 🛠️ Technologies Used

-   Python
-   OpenCV
-   YOLOv8
-   Ultralytics
-   NumPy

## 📁 Project Structure

    Crowd-People-Counter
    │
    ├── crowd.jpg
    │
    ├── crowd.mp4
    │
    ├── output/
    │
    ├── people_counter.py
    ├── image_detection.py
    ├── requirements.txt
    └── README.md

## ⚙️ Installation

### Step 1: Clone the Repository

    git clone https://github.com/tanisshgupta/Crowd_counter_.git

### Step 2: Navigate to Project Folder

    cd Crowd_Counter

### Step 3: Install Dependencies

    pip install -r requirements.txt

OR install individually:

    pip install numpy
    pip install opencv-python
    pip install ultralytics

## ▶️ Usage

### Run Webcam Detection

    python people_counter.py

### Run Image Detection

    python image_detection.py

### Run Video Detection

Change:

    cap = cv2.VideoCapture(0)

To:

    cap = cv2.VideoCapture("videos/crowd.mp4")

## 🎯 Applications

-   Crowd monitoring
-   Event management
-   Smart city surveillance
-   Public safety
-   Airports
-   Railway stations

## 👨‍💻 Author

Tanish Gupta
VIT University

## 📄 License

MIT License
