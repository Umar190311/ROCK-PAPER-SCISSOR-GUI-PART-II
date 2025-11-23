# Rock–Paper–Scissors GUI Using Tkinter
from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import random

root = Tk()
root.title("Rock Paper Scissors")
root.geometry("600x450")
root.configure(bg="lightblue")

rock_img = Image.open("rock.png").resize((120,120))
paper_img = Image.open("paper.png").resize((120,120))
scissors_img = Image.open("scissor.png").resize((120,120))

rock = ImageTk.PhotoImage(rock_img)
paper = ImageTk.PhotoImage(paper_img)
scissors = ImageTk.PhotoImage(scissors_img)


user_score = 0
comp_score = 0

def play(user_choice):
    global user_score, comp_score

    options = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(options)

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win!"
        user_score += 1
    else:
        result = "Computer Wins!"
        comp_score += 1

    messagebox.showinfo("Result", f"You chose: {user_choice}\n"
                                  f"Computer chose: {computer_choice}\n\n"
                                  f"{result}")

    update_score()

def update_score():
    user_label.config(text=f"Your Score: {user_score}")
    comp_label.config(text=f"Computer Score: {comp_score}")


title = Label(root, text="Rock Paper Scissors Game",
              bg="lightblue", fg="black",
              font=("Arial", 18, "bold"))
title.pack(pady=10)

# Score labels
user_label = Label(root, text="Your Score: 0", bg="lightblue", font=("Arial", 14))
user_label.pack()
comp_label = Label(root, text="Computer Score: 0", bg="lightblue", font=("Arial", 14))
comp_label.pack(pady=5)

# Buttons frame
frame = Frame(root, bg="lightblue")
frame.pack(pady=20)

# Rock Button
btn_rock = Button(frame, image=rock, command=lambda: play("Rock"))
btn_rock.grid(row=0, column=0, padx=20)

# Paper Button
btn_paper = Button(frame, image=paper, command=lambda: play("Paper"))
btn_paper.grid(row=0, column=1, padx=20)

# Scissors Button
btn_scissors = Button(frame, image=scissors, command=lambda: play("Scissors"))
btn_scissors.grid(row=0, column=2, padx=20)

# Exit button
exit_btn = Button(root, text="Exit Game", command=root.destroy,
                  bg="brown", fg="white", width=12)
exit_btn.pack(pady=20)

root.mainloop()
