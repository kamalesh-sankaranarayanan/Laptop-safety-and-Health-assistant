# 💻 Smart Laptop Safety & Health Assistant

A real-time laptop safety and health monitoring system using Arduino, Python, OpenCV, and sensors.

The system monitors:
- Laptop temperature
- Room lighting
- User presence
- Continuous laptop usage

and provides:
- Health reminders
- Smart notifications
- Safety alerts
- Real-time dashboard monitoring

---

# 🚀 Features

## 🔥 Temperature Monitoring
Detects overheating conditions near the laptop.

## 💡 Light Detection
Detects low-light environments to reduce eye strain.

## 👤 Face Detection
Uses OpenCV to detect user presence using webcam.

## ⏳ Usage Time Tracking
Tracks continuous laptop usage and reminds users to take breaks.

## 🔔 Smart Notifications
Provides:
- Desktop notifications
- Sound alerts
- Health suggestions

## 📊 Modern Dashboard
Interactive GUI dashboard built with Tkinter.

---

# 🛠 Technologies Used

## Hardware
- Arduino UNO
- LM35 Temperature Sensor
- LDR Sensor
- Jumper Wires

## Software
- Python
- OpenCV
- Tkinter
- PySerial
- PIL
- Arduino IDE

---

# 📂 Project Structure

```text
smart-laptop-safety-health-assistant/
│
├── arduino/
│   └── laptop_monitor.ino
│
├── python/
│   ├── notify.py
│   ├── manager.py
│   └── requirements.txt
│
├── screenshots/
│   ├── dashboard.png
│   ├── alerts.png
│   └── hardware.jpg
│
├── README.md
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/smart-laptop-safety-health-assistant.git
```

---

## 2️⃣ Install Python Libraries

```bash
pip install -r requirements.txt
```

---

## 3️⃣ Upload Arduino Code

Open:
```text
arduino/laptop_monitor.ino
```

Upload using Arduino IDE.

---

## 4️⃣ Run Python Application

```bash
python notify.py
```

---

# 📸 Screenshots

Add screenshots inside the `screenshots/` folder.

Example:

```md
![Dashboard](screenshots/dashboard.png)
```

---

# 🔮 Future Improvements

- AI posture detection
- Cloud monitoring
- Mobile app integration
- Voice assistant alerts
- Firebase real-time analytics
- Health analytics dashboard

---

# 🎯 Learning Outcomes

- Arduino sensor integration
- Python GUI development
- Computer vision with OpenCV
- Serial communication
- Real-time monitoring systems
- Desktop notification systems

---

# 👨‍💻 Author

Kamalesh S