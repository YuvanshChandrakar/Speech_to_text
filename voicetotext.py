import tkinter as tk
from tkinter import messagebox
from tkinter import scrolledtext
import speech_recognition as sr
import os
from datetime import datetime

# Function to recognize speech and display it
def record_note():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        status_label.config(text="🎙 Listening...", fg="blue")
        app.update()
        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio)
            note_box.insert(tk.END, text + "\n")
            status_label.config(text="✅ Note added", fg="green")
        except sr.UnknownValueError:
            status_label.config(text="❌ Could not understand", fg="red")
        except sr.RequestError:
            status_label.config(text="⚠ API error or no internet", fg="orange")
        except sr.WaitTimeoutError:
            status_label.config(text="⏱ No speech detected", fg="orange")
        except Exception as e:
            status_label.config(text="❗ Unexpected error", fg="red")
            messagebox.showerror("Error", str(e))

# Function to save notes to a dated file
def save_note():
    note_text = note_box.get("1.0", tk.END).strip()
    if note_text:
        filename = f"notes_{datetime.now().strftime('%Y-%m-%d')}.txt"
        with open(filename, "a", encoding="utf-8") as f:
            f.write(note_text + "\n")
        note_box.delete("1.0", tk.END)
        status_label.config(text=f"💾 Notes saved to {filename}", fg="green")
    else:
        messagebox.showinfo("Empty Note", "There's nothing to save.")

# Function to view saved notes
def view_notes():
    filename = f"notes_{datetime.now().strftime('%Y-%m-%d')}.txt"
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            saved = f.read()
        note_box.delete("1.0", tk.END)
        note_box.insert(tk.END, saved)
        status_label.config(text=f"📖 Viewing notes from {filename}", fg="blue")
    else:
        messagebox.showinfo("No Notes", "No notes saved today.")

# Function to clear notes
def clear_notes():
    note_box.delete("1.0", tk.END)
    status_label.config(text="🗑 Notes cleared", fg="gray")

# Exit confirmation
def on_closing():
    if messagebox.askokcancel("Quit", "Do you want to exit the app?"):
        app.destroy()

# GUI setup
app = tk.Tk()
app.title("Voice to Text Note Taker")
app.geometry("600x650")
app.resizable(False, False)
app.protocol("WM_DELETE_WINDOW", on_closing)

# Frame for title
title_frame = tk.Frame(app)
title_frame.pack(pady=10)

title = tk.Label(title_frame, text="🎤 Voice to Text Note Taker", font=("Arial", 18, "bold"))
title.pack()

# Scrollable note box
note_box = scrolledtext.ScrolledText(app, height=22, width=70, font=("Arial", 12))
note_box.pack(padx=10, pady=10)

# Frame for buttons
button_frame = tk.Frame(app)
button_frame.pack(pady=5)

record_btn = tk.Button(button_frame, text="🎙 Record", command=record_note, bg="#007acc", fg="white", font=("Arial", 12), width=15)
record_btn.grid(row=0, column=0, padx=5, pady=5)

save_btn = tk.Button(button_frame, text="💾 Save", command=save_note, bg="#28a745", fg="white", font=("Arial", 12), width=15)
save_btn.grid(row=0, column=1, padx=5, pady=5)

view_btn = tk.Button(button_frame, text="📚 View Today's Notes", command=view_notes, bg="#ffc107", fg="black", font=("Arial", 12), width=18)
view_btn.grid(row=0, column=2, padx=5, pady=5)

clear_btn = tk.Button(button_frame, text="🗑 Clear", command=clear_notes, bg="#dc3545", fg="white", font=("Arial", 12), width=10)
clear_btn.grid(row=0, column=3, padx=5, pady=5)

# Status label
status_label = tk.Label(app, text="", font=("Arial", 11), fg="gray")
status_label.pack(pady=10)

# Keyboard shortcuts
app.bind('<Control-r>', lambda event: record_note())
app.bind('<Control-s>', lambda event: save_note())
app.bind('<Control-v>', lambda event: view_notes())
app.bind('<Control-c>', lambda event: clear_notes())

app.mainloop()
