# VirtualMouse-OpenCV

# Hand Gesture Mouse Control 🖐️🖱️

This Python application allows you to control your mouse cursor using **hand gestures** captured via your webcam.  
It combines **OpenCV** for video processing and **Mediapipe** (via cvzone) for real-time hand tracking.  
With simple and intuitive gestures, you can move the cursor, perform clicks, and more — without touching the mouse!

---

## ✨ Features
- **Hand Tracking**: Real-time detection and tracking of hand landmarks using Mediapipe.  
- **Cursor Control**: Move the mouse cursor by pointing with your index finger.  
- **Gesture Actions**:  
  - 👉 Left Click  
  - ✌️ Right Click  
  - ✊ Drag & Drop  
  - 🖐️ Scroll (customizable)  
- **On-Screen Guidance**: Visual feedback with drawn landmarks, bounding box, and live status.

---

## 🚀 How It Works
1. Start the program — it will open your webcam.  
2. Show your hand in front of the camera.  
3. Perform gestures:  
   - **Index Finger Up** → Move cursor  
   - **Index + Middle Fingers Close** → Left Click  
   - **Thumb + Index Close** → Right Click  
   - (Other gestures can be customized in the code)  

---

## 🛠️ Tech Stack
- **Python**  
- **OpenCV**  
- **cvzone / Mediapipe**  
- **numpy**  
- **mouse** library  

---

## 🎯 Use Cases
- Touchless control for accessibility.  
- Fun computer vision project.  
- Basis for gesture-controlled applications.  

---

## 📌 Future Improvements
- Add more gestures (zoom, scroll, drag).  
- Multi-hand control.  
- GUI interface for calibration.  

---
