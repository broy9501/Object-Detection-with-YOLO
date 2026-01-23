# 🎥 Object Detection with YOLOv9 (Webcam + ROI)

## 📌 Overview
This project implements **real-time object detection** using a **YOLOv9 model** and a live **webcam feed**.  
It detects objects **only within a defined Region of Interest (ROI)** instead of the entire frame, improving efficiency and allowing focused detection in specific areas of the scene.

The system uses **OpenCV for video capture and display** and **Ultralytics YOLOv9** for deep learning–based object detection.

---

## 🎯 Project Objectives
- Perform real-time object detection using a webcam
- Apply detection **only within a specified area**
- Visualise bounding boxes and class predictions live
- Demonstrate practical computer vision using deep learning
- Reduce unnecessary computation outside the ROI

---

## 🧠 How It Works (Pipeline)
1. **Webcam Capture**
   - Video is captured from the default webcam using OpenCV.

2. **Region of Interest (ROI) Selection**
   - A rectangular area is defined within the frame.
   - Only this area is passed to the YOLO model for detection.

3. **YOLOv9 Inference**
   - The ROI is processed using a pre-trained `yolov9c.pt` model.
   - Predictions are filtered using a confidence threshold.

4. **Visualisation**
   - Detected objects are drawn on the ROI.
   - The ROI is placed back into the original frame.
   - A visible rectangle outlines the ROI.

5. **Live Display**
   - The annotated webcam feed is displayed in real time.

---

## 🛠️ Technologies Used
- **Python**
- **Ultralytics YOLOv9**
- **OpenCV (cv2)**
- **Pre-trained YOLOv9 model (`yolov9c.pt`)**

---

## 📥 Example Input
- Live webcam feed
- Objects entering the defined ROI

## 📤 Example Output
- Bounding boxes drawn around detected objects
- Labels and confidence scores
- ROI highlighted within the webcam frame

---

## ⚙️ Key Features
- ✅ Real-time detection
- ✅ ROI-based processing
- ✅ Confidence thresholding
- ✅ Live visual feedback
- ✅ Easily adjustable ROI coordinates

---

## 🔧 Configuration
You can modify the Region of Interest by changing:
```python
roiX1, roiY1 = 200, 100
roiX2, roiY2 = 450, 350
