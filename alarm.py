import tkinter as tk
from tkinter import filedialog, messagebox
from playsound import playsound
import threading
import time
import os

alarm_sound = "alarm.mp3"  # Default sound

# Start countdown
def start_countdown():
    try:
        minutes = int(min_entry.get())
        seconds = int(sec_entry.get())
        total_seconds = minutes * 60 + seconds
        if total_seconds <= 0:
            messagebox.showerror("Error", "Please enter a positive time.")
            return
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")
        return

    threading.Thread(target=run_countdown, args=(total_seconds,), daemon=True).start()

# Run countdown in background
def run_countdown(total_seconds):
    while total_seconds > 0:
        mins = total_seconds // 60
        secs = total_seconds % 60
        countdown_label.config(text=f"{mins:02d}:{secs:02d}")
        time.sleep(1)
        total_seconds -= 1
    playsound(alarm_sound)

# GUI setup
root = tk.Tk()
root.title("Python Countdown Timer")
root.geometry("400x250")
root.resizable(False, False)

# Countdown section
tk.Label(root, text="Countdown Timer").pack(pady=5)
min_entry = tk.Entry(root, width=5)
min_entry.insert(0, "0")
min_entry.pack(side=tk.LEFT, padx=(50, 5))
tk.Label(root, text="min").pack(side=tk.LEFT)
sec_entry = tk.Entry(root, width=5)
sec_entry.insert(0, "0")
sec_entry.pack(side=tk.LEFT, padx=5)
tk.Label(root, text="sec").pack(side=tk.LEFT)

tk.Button(root, text="Start Countdown", command=start_countdown).pack(pady=10)

countdown_label = tk.Label(root, text="00:00", font=("Arial", 24))
countdown_label.pack(pady=10)


root.mainloop()
