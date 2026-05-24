import tkinter as tk
from tkinter import Frame, Label
from PIL import Image, ImageTk
import cv2
import serial
import time
from datetime import datetime
from plyer import notification
import winsound


# ---------------- SETTINGS ----------------
COM_PORT = "COM7"      # Change if needed
BAUD_RATE = 9600
BREAK_TIME = 20        # Demo time in seconds. Change to 2700 for 45 mins
ALERT_COOLDOWN = 5     # Seconds between repeated alerts

# ---------------- SERIAL ----------------
ser = serial.Serial(COM_PORT, BAUD_RATE, timeout=1)
time.sleep(2)

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0)
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# ---------------- APP STATE ----------------
temperature = "--"
light_value = "--"
status_value = "NORMAL"
user_value = "ABSENT"
suggestion_value = "System running normally"

presence_start = None
break_sent = False
last_status = ""
last_alert_time = 0

# ---------------- COLORS ----------------
BG = "#050816"
CARD = "#0b1224"
BORDER = "#1d4ed8"
TEXT = "#e5e7eb"
CYAN = "#38bdf8"
GREEN = "#22c55e"
YELLOW = "#facc15"
RED = "#ef4444"

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("Smart Laptop Safety & Health Assistant")
root.geometry("1400x820")
root.configure(bg=BG)

# ---------------- HELPERS ----------------
def show_notification(title, message):
    notification.notify(title=title, message=message, timeout=6)

def create_card(parent, x, y, w, h, title):
    frame = Frame(parent, bg=CARD, highlightbackground=BORDER, highlightthickness=2)
    frame.place(x=x, y=y, width=w, height=h)
    label = Label(frame, text=title, bg=CARD, fg=TEXT, font=("Arial", 14, "bold"))
    label.pack(anchor="nw", padx=10, pady=8)
    return frame

# ---------------- LAYOUT ----------------
title = Label(
    root,
    text="SMART LAPTOP SAFETY & HEALTH ASSISTANT",
    bg=BG,
    fg=CYAN,
    font=("Arial", 24, "bold")
)
title.place(x=20, y=10)

clock_card = create_card(root, 20, 60, 460, 180, "TIME & DATE")
temp_card = create_card(root, 500, 60, 270, 180, "LAPTOP TEMPERATURE")
light_card = create_card(root, 790, 60, 270, 180, "LIGHT STATUS")
status_card = create_card(root, 1080, 60, 290, 180, "SYSTEM STATUS")

camera_card = create_card(root, 20, 260, 680, 500, "USER CAMERA")
user_card = create_card(root, 720, 260, 300, 240, "USER PRESENCE")
tips_card = create_card(root, 1040, 260, 330, 280, "HEALTH / SAFETY TIPS")
sensor_card = create_card(root, 720, 520, 650, 240, "LIVE SENSOR DETAILS")

# ---------------- CLOCK CARD ----------------
clock_label = Label(clock_card, text="00:00:00", bg=CARD, fg="white",
                    font=("Arial", 56, "bold"))
clock_label.pack(pady=(10, 0))

date_label = Label(clock_card, text="01/01/2026", bg=CARD, fg=TEXT,
                   font=("Arial", 24))
date_label.pack()

day_label = Label(clock_card, text="Monday", bg=CARD, fg=CYAN,
                  font=("Arial", 20))
day_label.pack()

# ---------------- TEMP CARD ----------------
temp_value_label = Label(temp_card, text="-- °C", bg=CARD, fg="white",
                         font=("Arial", 42, "bold"))
temp_value_label.pack(expand=True)

# ---------------- LIGHT CARD ----------------
light_status_label = Label(light_card, text="--", bg=CARD, fg="white",
                           font=("Arial", 34, "bold"))
light_status_label.pack(expand=True)

# ---------------- SYSTEM STATUS CARD ----------------
status_main_label = Label(status_card, text="NORMAL", bg=CARD, fg=GREEN,
                          font=("Arial", 34, "bold"))
status_main_label.pack(pady=(25, 10))

status_desc_label = Label(status_card, text="No immediate issue detected",
                          bg=CARD, fg=TEXT, font=("Arial", 16), wraplength=240, justify="center")
status_desc_label.pack()

# ---------------- CAMERA CARD ----------------
camera_label = Label(camera_card, bg="black")
camera_label.pack(padx=10, pady=10)

# ---------------- USER CARD ----------------
user_presence_label = Label(user_card, text="ABSENT", bg=CARD, fg=YELLOW,
                            font=("Arial", 34, "bold"))
user_presence_label.pack(pady=(40, 10))

user_timer_label = Label(user_card, text="Usage Time: 0 sec", bg=CARD, fg=TEXT,
                         font=("Arial", 18))
user_timer_label.pack()

# ---------------- TIPS CARD ----------------
tip1 = Label(tips_card, text="• Improve ventilation if heat rises", bg=CARD, fg=TEXT, font=("Arial", 15), anchor="w")
tip1.pack(fill="x", padx=12, pady=(20, 6))

tip2 = Label(tips_card, text="• Turn on light in low-light conditions", bg=CARD, fg=TEXT, font=("Arial", 15), anchor="w")
tip2.pack(fill="x", padx=12, pady=6)

tip3 = Label(tips_card, text="• Blink and look away from screen", bg=CARD, fg=TEXT, font=("Arial", 15), anchor="w")
tip3.pack(fill="x", padx=12, pady=6)

tip4 = Label(tips_card, text="• Stretch neck and shoulders", bg=CARD, fg=TEXT, font=("Arial", 15), anchor="w")
tip4.pack(fill="x", padx=12, pady=6)

tip5 = Label(tips_card, text="• Drink water during long usage", bg=CARD, fg=TEXT, font=("Arial", 15), anchor="w")
tip5.pack(fill="x", padx=12, pady=6)

# ---------------- SENSOR DETAILS CARD ----------------
sensor_temp_label = Label(sensor_card, text="Temperature : -- °C", bg=CARD, fg=TEXT,
                          font=("Arial", 20))
sensor_temp_label.pack(anchor="w", padx=20, pady=(25, 10))

sensor_light_label = Label(sensor_card, text="Light Value : --", bg=CARD, fg=TEXT,
                           font=("Arial", 20))
sensor_light_label.pack(anchor="w", padx=20, pady=10)

sensor_user_label = Label(sensor_card, text="User        : ABSENT", bg=CARD, fg=TEXT,
                          font=("Arial", 20))
sensor_user_label.pack(anchor="w", padx=20, pady=10)

sensor_suggestion_label = Label(sensor_card, text="Suggestion  : System running normally", bg=CARD, fg=CYAN,
                                font=("Arial", 18), wraplength=600, justify="left")
sensor_suggestion_label.pack(anchor="w", padx=20, pady=10)

# ---------------- MAIN UPDATE ----------------
def update_dashboard():
    global temperature, light_value, status_value, user_value
    global presence_start, break_sent, last_status, last_alert_time, suggestion_value

    # Clock
    now = datetime.now()
    clock_label.config(text=now.strftime("%H:%M:%S"))
    date_label.config(text=now.strftime("%d/%m/%Y"))
    day_label.config(text=now.strftime("%A"))

    # Read serial
    try:
        while ser.in_waiting:
            data = ser.readline().decode(errors="ignore").strip()
            print("RAW:", data)

            if data.startswith("STATUS:"):
                status_value = data.split(":", 1)[1]

            elif data.startswith("TEMP:"):
                try:
                    temperature = round(float(data.split(":", 1)[1]), 2)
                except:
                    pass

            elif data.startswith("LIGHT:"):
                try:
                    light_value = int(data.split(":", 1)[1])
                except:
                    pass
    except Exception as e:
        print("Serial error:", e)

    # Camera and face detection
    ret, frame = cap.read()
    usage_time = 0

    if ret:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.2, 4)

        if len(faces) > 0:
            user_value = "PRESENT"
            if presence_start is None:
                presence_start = time.time()
                break_sent = False
            else:
                usage_time = int(time.time() - presence_start)
                if usage_time >= BREAK_TIME and not break_sent:
                    winsound.Beep(800, 300)
                    notification.notify(
                        title="⏳ Health Reminder",
                        message="You have been using the laptop continuously.\n\nPlease:\n• Take a short break\n• Blink your eyes\n• Stretch your body\n• Drink water",
                        timeout=6
                    )
                    break_sent = True
        else:
            user_value = "ABSENT"
            presence_start = None
            break_sent = False

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (56, 189, 248), 2)

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame)
        img = img.resize((650, 430))
        imgtk = ImageTk.PhotoImage(image=img)
        camera_label.imgtk = imgtk
        camera_label.configure(image=imgtk)

    # Status notifications with sound
    if status_value != last_status and (time.time() - last_alert_time > ALERT_COOLDOWN):
        if status_value == "OVERHEAT":
            winsound.Beep(1500, 700)
            notification.notify(
                title="🔥 Laptop Overheat Alert",
                message="High temperature detected near your laptop.\n\nSuggestions:\n• Improve ventilation\n• Avoid soft surfaces\n• Take a short break",
                timeout=6
            )
            suggestion_value = "Improve ventilation or stop usage for some time."

        elif status_value == "LOW_LIGHT":
            winsound.Beep(1000, 400)
            notification.notify(
                title="💡 Low Light Warning",
                message="Poor lighting detected.\n\nSuggestions:\n• Turn on room lights\n• Reduce screen brightness strain\n• Maintain proper posture",
                timeout=6
            )
            suggestion_value = "Turn on room light to reduce eye strain."

        else:
            suggestion_value = "System running normally"

        last_status = status_value
        last_alert_time = time.time()

    # Temperature card
    temp_value_label.config(text=f"{temperature} °C")

    # Light card
    if light_value != "--":
        if light_value < 900:
            light_status_label.config(text="LOW", fg=YELLOW)
        else:
            light_status_label.config(text="GOOD", fg=GREEN)

    # User card
    if user_value == "PRESENT":
        user_presence_label.config(text="PRESENT", fg=GREEN)
    else:
        user_presence_label.config(text="ABSENT", fg=YELLOW)

    user_timer_label.config(text=f"Usage Time: {usage_time} sec")

    # Status card
    if status_value == "OVERHEAT":
        status_main_label.config(text="OVERHEAT", fg=RED)
        status_desc_label.config(text="High temperature detected near laptop")

    elif status_value == "LOW_LIGHT":
        status_main_label.config(text="LOW LIGHT", fg=YELLOW)
        status_desc_label.config(text="Poor lighting detected around workspace")

    else:
        status_main_label.config(text="NORMAL", fg=GREEN)
        status_desc_label.config(text="No immediate issue detected")

    # Sensor details
    sensor_temp_label.config(text=f"Temperature : {temperature} °C")
    sensor_light_label.config(text=f"Light Value : {light_value}")
    sensor_user_label.config(text=f"User        : {user_value}")
    sensor_suggestion_label.config(text=f"Suggestion  : {suggestion_value}")

    root.after(500, update_dashboard)

def on_close():
    cap.release()
    ser.close()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_close)
update_dashboard()
root.mainloop()