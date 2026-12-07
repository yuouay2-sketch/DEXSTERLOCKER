import tkinter as tk
from PIL import Image, ImageTk
import os
import sys
import requests
import random
import string

# --- НАСТРОЙКИ ---
IMAGE_PATH = "minecraft_meme.jpg"
AUDIO_FILE = "2.mp3"
FFPLAY_PATH = "ffplay"
PASSWORD = "12571doxkillsand12"

# 2. Звук
if sys.platform == "win32":
    os.system(f'start /B {FFPLAY_PATH} -nodisp -autoexit -loglevel quiet "{AUDIO_FILE}"')
else:
    os.system(f'{FFPLAY_PATH} -nodisp -autoexit -loglevel quiet "{AUDIO_FILE}" &')

# 3. Окно на весь экран
root = tk.Tk()
root.configure(bg="black")
root.attributes("-fullscreen", True)
root.attributes("-topmost", True)

# 4. Чистим буфер
root.clipboard_clear()
root.update()

# 5. Картинка
try:
    img = Image.open(IMAGE_PATH)
    screen_w = root.winfo_screenwidth()
    screen_h = root.winfo_screenheight()
    img.thumbnail((screen_w, screen_h), Image.Resampling.LANCZOS)
    photo = ImageTk.PhotoImage(img)
    bg_label = tk.Label(root, image=photo, bg="black")
    bg_label.place(relx=0.5, rely=0.5, anchor="center")
except Exception as e:
    print(f"Ошибка картинки: {e}")

# 6. Окно DOXKILL
frame = tk.Frame(root, bg="black", bd=3, relief="solid",
                 highlightbackground="red", highlightthickness=3)
frame.place(relx=0.5, rely=0.5, anchor="center")

title = tk.Label(frame, text="DOXKILL", font=("Arial", 40, "bold"), fg="red", bg="black")
title.pack(pady=(20, 10), padx=40)

subtitle = tk.Label(frame, text="Код отправлен в Telegram. Введите пароль:", font=("Arial", 16), fg="white", bg="black")
subtitle.pack(pady=5)

entry = tk.Entry(frame, show="*", font=("Arial", 20), width=25, bg="#222", fg="white", insertbackground="white")
entry.pack(pady=10)
entry.focus_set()

def stop_audio():
    if sys.platform == "win32":
        os.system("taskkill /f /im ffplay.exe >nul 2>&1")
    else:
        os.system("pkill ffplay")

def check_password(event=None):
    if entry.get() == PASSWORD:
        stop_audio()
        root.destroy()
    else:
        title.config(text="ДОСТУП ЗАПРЕЩЕН", fg="red")
        subtitle.config(text="Неверный пароль. Попробуй еще раз.", fg="white")
        entry.delete(0, tk.END)

button = tk.Button(frame, text="ВОЙТИ", font=("Arial", 16, "bold"), bg="red", fg="white", command=check_password)
button.pack(pady=(0, 20), padx=40)

entry.bind("<Return>", check_password)
root.bind("<Escape>", lambda e: (stop_audio(), root.destroy()))

root.mainloop()
