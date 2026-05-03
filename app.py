import tkinter as tk
from tkinter import messagebox
import pyttsx3
from gtts import gTTS

# Initialize engine
engine = pyttsx3.init()

def speak_text():
    text = text_box.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Warning", "Please enter some text")
        return

    engine.setProperty('rate', 150)
    engine.setProperty('volume', 1.0)

    engine.say(text)
    engine.runAndWait()

def save_audio():
    text = text_box.get("1.0", tk.END).strip()
    if not text:
        messagebox.showwarning("Warning", "Please enter some text")
        return

    tts = gTTS(text=text, lang='en')
    tts.save("output.mp3")
    messagebox.showinfo("Saved", "Audio saved as output.mp3")

# GUI setup
root = tk.Tk()
root.title("Text to Speech App")
root.geometry("400x300")

text_box = tk.Text(root, height=10, width=40)
text_box.pack(pady=10)

speak_btn = tk.Button(root, text="🔊 Speak", command=speak_text)
speak_btn.pack(pady=5)

save_btn = tk.Button(root, text="💾 Save as MP3", command=save_audio)
save_btn.pack(pady=5)

root.mainloop()