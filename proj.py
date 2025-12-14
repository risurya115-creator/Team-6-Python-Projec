import tkinter as tk
from tkinter import messagebox
import time
import random

texts = [
    "The quick brown fox jumps over the lazy dog.",
    "Typing fast is a useful skill to practice every day.",
    "Python is fun and easy to learn for beginners.",
    "Practice makes perfect when learning to type quickly.",
    "Consistency is the key to improving typing accuracy.",
    "Focus on accuracy first, then work on speed.",
    "Regular typing practice improves muscle memory.",
    "Learning touch typing saves a lot of time.",
    "A calm mind helps you type more efficiently.",
]

start_time = 0
running = False
history = []

def start_test():
    global start_time, running
    result_label.config(text="")
    typed_box.delete(1.0, tk.END)
    entry.delete(0, tk.END)
    text_label.config(text=random.choice(texts))
    start_time = time.time()
    running = True
    update_timer()

def update_timer():
    if running:
        elapsed = int(time.time() - start_time)
        timer_label.config(text=f"Time: {elapsed}s")
        root.after(1000, update_timer)

def highlight_text(event=None):
    typed = entry.get()
    original = text_label.cget("text")
    typed_box.delete(1.0, tk.END)
    for i in range(len(typed)):
        if i < len(original) and typed[i] == original[i]:
            typed_box.insert(tk.END, typed[i], "correct")
        else:
            typed_box.insert(tk.END, typed[i], "wrong")

def finish_test():
    global running
    running = False

    typed = entry.get()
    original = text_label.cget("text")
    total_time = time.time() - start_time

    words = len(typed.split())
    wpm = words / (total_time / 60) if total_time > 0 else 0

    typed_words = typed.split()
    original_words = original.split()
    correct = sum(1 for tw, ow in zip(typed_words, original_words) if tw == ow)
    accuracy = (correct / len(original_words)) * 100 if original_words else 0

    if wpm < 20:
        grade = "Beginner"
    elif wpm < 40:
        grade = "Average"
    elif wpm < 60:
        grade = "Good"
    elif wpm < 80:
        grade = "Very Good"
    else:
        grade = "Excellent"

    result_label.config(
        text=f"WPM: {wpm:.2f}\nAccuracy: {accuracy:.2f}%\nGrade: {grade}\nTime: {total_time:.2f}s"
    )

    history.append({"wpm": wpm, "accuracy": accuracy, "time": total_time})

def show_history():
    if not history:
        messagebox.showinfo("History", "No tests taken yet.")
        return

    msg = ""
    for i, score in enumerate(history, start=1):
        msg += f"{i}. WPM: {score['wpm']:.2f}, Accuracy: {score['accuracy']:.2f}%, Time: {score['time']:.2f}s\n"

    messagebox.showinfo("Test History", msg)

root = tk.Tk()
root.title("Typing Speed Tester")
root.geometry("600x550")

tk.Label(root, text="Typing Speed Tester", font=("Arial", 18, "bold")).pack(pady=10)

text_label = tk.Label(root, text=random.choice(texts), wraplength=500, font=("Arial", 12))
text_label.pack(pady=10)

entry = tk.Entry(root, width=60, font=("Arial", 12))
entry.pack(pady=10)
entry.bind("<KeyRelease>", highlight_text)

typed_box = tk.Text(root, width=60, height=4, font=("Arial", 12))
typed_box.tag_config("correct", foreground="green")
typed_box.tag_config("wrong", foreground="red")
typed_box.pack(pady=5)

tk.Button(root, text="Start", command=start_test).pack(pady=5)
tk.Button(root, text="Finish", command=finish_test).pack(pady=5)
tk.Button(root, text="Show History", command=show_history).pack(pady=5)

timer_label = tk.Label(root, text="Time: 0s", font=("Arial", 12))
timer_label.pack()

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=20)

root.mainloop()
