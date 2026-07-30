# 💻 Smart Laptop Safety & Health Assistant

> A real-time laptop safety and health monitoring system built with Arduino, Python, OpenCV, and environmental sensors.

The assistant monitors laptop temperature, room lighting, user presence, and continuous usage time. It combines live sensor data with a desktop dashboard to provide health reminders, smart notifications, and safety alerts.

## ✨ Features

- **Temperature monitoring** — detects overheating conditions near the laptop.
- **Light detection** — identifies low-light environments that may cause eye strain.
- **Face detection** — uses OpenCV and a webcam to detect user presence.
- **Usage tracking** — monitors continuous laptop use and reminds users to take breaks.
- **Smart alerts** — provides desktop notifications, sounds, and health suggestions.
- **Live dashboard** — displays sensor readings and system status in a Tkinter interface.

## 📸 Project Preview

### Live monitoring dashboard

<p align="center">
  <img src="./screenshots/ui.jpeg" alt="Smart Laptop Safety and Health Assistant live dashboard" width="900">
</p>

### User-presence monitoring

<p align="center">
  <img src="./screenshots/ui_present.jpeg" alt="Dashboard showing user-presence detection" width="900">
</p>

### Hardware setup

<p align="center">
  <img src="./screenshots/hardware1.jpeg" alt="Arduino and sensor hardware setup" width="460">
</p>

## 🛠️ Technology

| Hardware | Software |
| --- | --- |
| Arduino UNO | Python |
| LM35 temperature sensor | OpenCV |
| LDR light sensor | Tkinter |
| Jumper wires | PySerial and Pillow |

## 📂 Project Structure

```text
smart-laptop-safety-health-assistant/
├── arduino/
│   └── laptop_monitor.ino
├── python/
│   ├── project_notify.py
│   ├── manager.py
│   └── requirements.txt
├── screenshots/
│   ├── hardware1.jpeg
│   ├── ui.jpeg
│   └── ui_present.jpeg
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd smart-laptop-safety-health-assistant
```

### 2. Install the Python dependencies

```bash
pip install -r python/requirements.txt
```

### 3. Upload the Arduino sketch

Open `arduino/laptop_monitor.ino` in the Arduino IDE, select the correct board and port, and upload it to the Arduino UNO.

### 4. Run the application

```bash
python python/project_notify.py
```

> Before running the application, make sure the Arduino is connected and the configured serial port matches your system.

## 🔮 Future Improvements

- AI-powered posture detection
- Cloud and mobile monitoring
- Voice-assistant alerts
- Firebase real-time analytics
- Long-term health analytics

## 🎯 Learning Outcomes

- Arduino sensor integration
- Python GUI development
- Computer vision with OpenCV
- Serial communication
- Real-time monitoring and desktop notifications

## 👨‍💻 Author

**Kamalesh S**
