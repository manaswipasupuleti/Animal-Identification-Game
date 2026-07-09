import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import random

# --------------------------
# Animal Data
# --------------------------

animals = [
    {
        "image": "images/lion.jpg",
        "answer": "Lion",
        "options": ["Lion", "Tiger", "Elephant", "Monkey"]
    },
    {
        "image": "images/tiger.jpg",
        "answer": "Tiger",
        "options": ["Zebra", "Tiger", "Lion", "Monkey"]
    },
    {
        "image": "images/elephant.jpg",
        "answer": "Elephant",
        "options": ["Monkey", "Elephant", "Tiger", "Lion"]
    },
    {
        "image": "images/monkey.jpg",
        "answer": "Monkey",
        "options": ["Lion", "Monkey", "Elephant", "Zebra"]
    },
    {
        "image": "images/zebra.jpg",
        "answer": "Zebra",
        "options": ["Tiger", "Monkey", "Zebra", "Lion"]
    }
]

random.shuffle(animals)

score = 0
current = 0


# --------------------------
# Functions
# --------------------------

def load_question():
    global current

    if current >= len(animals):
        messagebox.showinfo(
            "Game Over",
            f"Final Score: {score}/{len(animals)}"
        )
        root.destroy()
        return

    animal = animals[current]

    image = Image.open(animal["image"])
    image = image.resize((350, 250))
    photo = ImageTk.PhotoImage(image)

    image_label.config(image=photo)
    image_label.image = photo

    score_label.config(text=f"Score : {score}")

    random.shuffle(animal["options"])

    for i in range(4):
        buttons[i].config(text=animal["options"][i])


def check_answer(choice):

    global score
    global current

    if choice == animals[current]["answer"]:
        score += 1
        messagebox.showinfo("Correct", "Correct Answer!")
    else:
        messagebox.showerror(
            "Wrong",
            f"Wrong!\nCorrect Answer: {animals[current]['answer']}"
        )

    current += 1
    load_question()


# --------------------------
# GUI
# --------------------------

root = tk.Tk()
root.title("Animal Identification Game")
root.geometry("500x500")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Guess the Animal",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

image_label = tk.Label(root)
image_label.pack()

score_label = tk.Label(
    root,
    text="Score : 0",
    font=("Arial", 14)
)
score_label.pack(pady=10)

buttons = []

for i in range(4):
    btn = tk.Button(
        root,
        width=20,
        font=("Arial", 12),
        command=lambda i=i: check_answer(buttons[i]["text"])
    )
    btn.pack(pady=5)
    buttons.append(btn)

load_question()

root.mainloop()