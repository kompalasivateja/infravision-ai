# 🚧 InfraVision AI — Pothole Detection & Automated Reporting

> An intelligent road monitoring system that detects potholes in real time using **YOLOv8** and automatically reports them to authorities via email with GPS-tagged evidence.

---

## 📋 Table of Contents
- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Key Features](#key-features)
- [System Architecture](#system-architecture)
- [Technologies Used](#technologies-used)
- [Installation & Setup](#installation--setup)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Testing](#testing)
- [Results](#results)
- [Future Scope](#future-scope)
- [Team](#team)

---

## Overview

InfraVision AI transforms traditional, slow, and reactive road inspection into a **proactive and automated workflow**. The system uses the YOLOv8 model to analyze video frames captured from a smartphone camera, identifies road defects, and automatically sends email alerts with GPS-tagged photographic evidence to the concerned authorities.

---

## Problem Statement

Road maintenance remains inefficient due to:
- Manual inspection methods that are slow and labor-intensive
- Reactive systems that detect potholes only after damage occurs
- Lack of automation in reporting and follow-up processes
- High cost of advanced technologies like LiDAR systems

---

## Key Features

| Feature | Description |
|---|---|
| 🔍 Real-time Detection | Pothole detection from live video using YOLOv8 |
| 📧 Automated Reporting | Email alerts with photographic evidence sent instantly |
| 📍 GPS Geotagging | Location coordinates and Google Maps link in every report |
| 📊 Severity Classification | Classifies potholes based on bounding box coverage |
| 🖥️ Web Dashboard | Interactive Streamlit interface with login/signup |
| 💰 Cost-Effective | Uses existing smartphone hardware — no LiDAR required |

---

## System Architecture

```
Input Layer
    └── Mobile camera / uploaded video or image

Processing Layer
    ├── Frame extraction (OpenCV)
    ├── Pothole detection (YOLOv8)
    └── Severity estimation & GPS tagging

Output Layer
    ├── Streamlit web dashboard
    ├── Automated email report (SMTP)
    └── SQLite user database
```

---

## Technologies Used

### Software
- **Python 3.9+**
- **YOLOv8** — Ultralytics object detection
- **PyTorch** — Deep learning backend
- **Streamlit** — Web dashboard
- **OpenCV** — Video/image processing
- **SQLite** — User authentication database
- **SMTP (Gmail)** — Email automation
- **python-dotenv** — Secure credential management

### Hardware Requirements
- Smartphone camera (Android/iOS)
- CPU: Intel i5 or better (multi-core)
- RAM: Minimum 8 GB
- Storage: 256 GB SSD recommended

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/infravision-ai.git
cd infravision-ai
```

### 2. Create a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download the Model

The trained YOLOv8 model (`best.pt`) is **not included in the repository** due to its size.

> ⬇️ Download `best.pt` from the [Releases](https://github.com/<your-username>/infravision-ai/releases) page and place it in the project root.

---

## Configuration

### Set Up Email Credentials

Copy the environment template and fill in your values:

```bash
cp .env.example .env
```

Edit `.env`:

```
SENDER_EMAIL=your_email@gmail.com
SENDER_PASSWORD=your_16char_app_password
ROAD_DEPT_EMAIL=road_dept@example.com
```

> ⚠️ Use a **Gmail App Password**, not your main Gmail password.  
> Generate one at: https://myaccount.google.com/apppasswords

---

## Usage

### Run the Application

```bash
streamlit run app.py
```

### Steps
1. Open the app in your browser (default: `http://localhost:8501`)
2. **Sign Up** for an account or **Log In**
3. Select input mode: **Image** or **Live Camera / Video**
4. Upload your file or take a photo
5. Click **Analyze** — the AI will detect potholes
6. If a critical pothole is found, an email report is automatically sent

---

## Project Structure

```
infravision-ai/
│
├── app.py                  # Main Streamlit application
├── generate_gps.py         # GPS simulation script (generates gps_log.csv)
├── test_email.py           # Standalone email test script
│
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template (safe to commit)
├── .gitignore              # Git ignore rules
└── README.md               # Project documentation
```

> **Not tracked by Git** (see `.gitignore`):  
> `best.pt`, `users.db`, `*.mp4`, `evidence.jpg`, `gps_log.csv`, `.env`

---

## Testing

The system has been validated through:

- ✅ **Unit Testing** — Individual functions (hashing, DB operations, detection)
- ✅ **Integration Testing** — Pipeline consistency across modules
- ✅ **Functional Testing** — Different input qualities (day, night, blur)
- ✅ **End-to-End Testing** — Full automated reporting workflow

To test the email configuration independently:

```bash
python test_email.py
```

---

## Results

- ✅ Accurate real-time detection of potholes
- ✅ Successful automated email reporting with GPS coordinates
- ✅ Reduced manual inspection effort
- ✅ Faster response times for road authorities

---

## Future Scope

- 🏙️ Centralized municipal dashboard for city-wide monitoring
- 🚛 Integration with commercial vehicle fleets for crowdsourced data
- 📱 Edge device deployment for offline processing
- 🌙 Enhanced detection in low-light and night conditions

---

## Team

| Name | Role |
|---|---|
| Tanisha Mandal | Developer |
| Dontha Bala Vishnu Vardhan Goud | Developer |
| Gottam Anish Reddy | Developer |

**Guide:** Mr. B. Srinivasulu  
**Department:** CSE (AI and ML)  
**Institution:** Vidya Jyothi Institute of Technology
