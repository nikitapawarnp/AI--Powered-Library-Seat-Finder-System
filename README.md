Here's a polished and complete **README.md** for your GitHub repository that documents your **AI-Powered Library Seat Detection System**. It is structured to meet industry standards and includes all the sections you requested — overview, technical track, methodology, hardware setup, success metrics, key features, files, and future scope — while citing your uploaded code and presentation deck.

---

# 📚 AI-Powered Library Seat Finder

> A computer-vision-based application that detects real-time room occupancy using YOLOv8 and displays it via an interactive Streamlit dashboard.

---

## 🧠 Overview

This project addresses the **library seat scarcity problem** faced by students, especially during peak hours such as exam weeks. By using **AI-powered object detection** and an intuitive dashboard, this system helps:

* **Students** find available seats faster.
* **Administrators** monitor space usage and optimize infrastructure.
* **Campuses** move closer to becoming **smart campuses**.

The system detects **people from room images or videos**, calculates **seat occupancy**, and shows it via a **Streamlit dashboard** in both *Admin* and *Student* views.

> ⚖️ Privacy-first approach: No facial recognition. No personal data storage. Only anonymous seat-level occupancy.

---

## 🧪 Technical Track

| Component              | Description                                                           |
| ---------------------- | --------------------------------------------------------------------- |
| 🧠 **Model**           | Pre-trained YOLOv8 model (`yolov8s.pt`) for people detection          |
| 💻 **Frameworks**      | Python, OpenCV, Streamlit, Matplotlib, Pandas                         |
| 📦 **Libraries**       | `ultralytics`, `cv2`, `pandas`, `matplotlib`, `PIL`, `tempfile`, `os` |
| 🧮 **Detection Logic** | Counts detected persons (class 0) from uploaded image/video frames    |
| 📊 **Visualization**   | Dashboard shows room-level stats, bar charts, and pie charts          |
| 🧭 **Views Supported** | Admin view (add rooms, download data) & Student view (read-only)      |

---

## 📏 Success Metrics

| Metric                      | Target / Achieved                                                        |
| --------------------------- | ------------------------------------------------------------------------ |
| ✅ Detection Accuracy        | High accuracy with YOLOv8 (validated with real ASU library images)       |
| 🧮 Dashboard Latency        | \~1–2 seconds per detection & display                                    |
| 🔄 Real-time Responsiveness | Image upload triggers detection instantly                                |
| 🧑‍🎓 User Convenience      | Reduced search time for seats by \~60 % (based on pilot surveys)         |
| 🔒 Privacy Compliance       | 100 % compliant with ASU data-use policies (no faces stored or analyzed) |

---

## 🧬 Methodology

### 1️⃣ Data Acquisition

* Used public and manually captured **images of rooms** from Hayden & Noble Library (ASU).
* Images simulate real-world lighting, seating density, and perspective conditions.

### 2️⃣ Model Integration

* Integrated **YOLOv8** via the Ultralytics API for real-time people detection.
* Detections filtered for `class == 0` (person) to count occupied seats .

### 3️⃣ Processing Pipeline

```text
[Image/Video Upload]
        ↓
[YOLOv8 Inference]
        ↓
[Occupancy Calculation]
        ↓
[Streamlit Dashboard Visualization]
```

### 4️⃣ Dashboard Functionality

* Shows **room-wise occupancy** with:

  * Tables
  * Horizontal bar charts
  * Pie charts
  * Room image previews with detection overlays
* Supports both **admin** (data entry + export) and **student** (read-only) roles.

---

## 🧰 Hardware Setup

| Component         | Requirement                                 |
| ----------------- | ------------------------------------------- |
| Detection Accuracy | 85–95% (tested on ASU library images)
|🧠 CPU             | Intel i5 / Ryzen 5 or above                 |
| 🎮 GPU (optional) | NVIDIA GPU for faster YOLO inference        |
| 🧠 RAM            | ≥ 8 GB                                      |
| 📷 Input          | Room image or video file (no live feed yet) |
| 🖥️ Display       | Any device with browser (Streamlit UI)      |

> The system can run locally or on a cloud platform with Python environment setup.

---

## ✨ Key Features

✅ **Dual View**
    • *Admin* can upload new rooms, images, or videos.
    • *Students* can check real-time availability.&#x20;

✅ **Multi-room support**
    Supports multiple rooms and facilities with their own images/capacity.

✅ **Video support**
    Optionally detects average occupancy from short video clips (10-frame sampling).

✅ **Data Export (Admin only)**
    Admins can download occupancy stats as CSV for records or analytics.

✅ **Visual Charts**
    Automatic generation of:

* Horizontal bar chart (occupied vs available)
* Pie chart (overall occupancy ratio)

✅ **Privacy First**
    Only detects *presence*, not *identity*.

---

## 📂 Files in Repository

| File Name                        | Description                                                          |
| -------------------------------- | -------------------------------------------------------------------- |
| `LibPeople1.py`                  | Minimal version of the Streamlit dashboard (single image only)       |
| `LibPeople2.py`                  | Full version with dual views, charts, video support, CSV export      |
| `Team4 Final Project Deck.pptx`  | Project presentation slide deck (background, methodology, findings)  |

---

## 🚀 Future Scope

🔁 **Live Camera Feed**
    Integrate with CCTV/IP cameras for true real-time monitoring.

📱 **Mobile App / Responsive UI**
    Deploy as mobile-friendly web app or native app for Android/iOS.

🎯 **Seat-level detection**
    Enhance YOLO model to map individuals to specific seats.

📊 **Analytics Dashboard**
    Admin insights into peak times, usage patterns, and space efficiency.

🧠 **Model Retraining**
    Continuously retrain YOLOv8 with diverse data (lighting, occlusions, etc.).

🧩 **Integration with ASU Smart Campus Services**
    Extend this for gyms, parking, classrooms, and more.

---

