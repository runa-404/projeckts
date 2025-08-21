import random
import tkinter as tk
import keyboard
import customtkinter as ctk

#variable
user_choice = None
user_ready = False

rock_win = False
scissors_win = False
paper_win = False

bot_win = False
user_win = False

bot_choice = None


#defs
def click_Butoon0():
    global user_choice
    user_choice = "rock"
    if user_choice == "rock":
        Frame0.configure(fg_color="#bec712")
        Frame1.configure(fg_color="#1ab08d")
        Frame2.configure(fg_color="#1ab08d")

def click_Butoon1():
    global user_choice
    user_choice = "scissors"
    if user_choice == "scissors":
        Frame1.configure(fg_color="#bec712")
        Frame0.configure(fg_color="#1ab08d")
        Frame2.configure(fg_color="#1ab08d")

def click_Butoon2():
    global user_choice
    user_choice = "paper"
    if user_choice == "paper":
        Frame2.configure(fg_color="#bec712")
        Frame0.configure(fg_color="#1ab08d")
        Frame1.configure(fg_color="#1ab08d")

def click_Butoon3():
    global user_choice, user_ready, scissors_win, paper_win, rock_win, bot_win, user_win, bot_choice
    bot_choice = random.choice(["rock", "scissors", "paper"])
    Label1.configure(text=f"Bot choice is : '{bot_choice}'")
    user_ready = True
    # rock
    if user_choice == "rock":
        scissors_win = False
        paper_win = True
        if bot_choice == "paper":
            bot_win = True
            if bot_win == True:
                    Label2.configure(text="You lose!")

        elif bot_choice == "scissors":
            user_win = True
            if user_win == True:
                    Label2.configure(text="You win!")

        elif bot_choice == "rock":
                Label2.configure(text="Draw!")
    # scissors
    elif user_choice == "scissors":
        paper_win = False
        rock_win = True
        if bot_choice == "rock":
            bot_win = True
            if bot_win == True:
                Label2.configure(text="You lose!")


        elif bot_choice == "scissors":
                Label2.configure(text="Draw!")

        elif bot_choice == "paper":
            user_win = True
            if user_win == True:
                    Label2.configure(text="You win!")

    # paper
    elif user_choice == "paper":
        scissors_win = True
        rock_win = False

        if bot_choice == "rock":
            user_win = True
            if user_win == True:
                Label2.configure(text="You win!")


        elif bot_choice == "scissors":
            bot_win = True
            if bot_win == True:
                Label2.configure(text="You lose!")


        elif bot_choice == "paper":
            Label2.configure(text="Draw!")


def exit_app(event):
    root.destroy()


#Gui
root = ctk.CTk()
root.geometry("584x300")
root.title("Rock, scissors, paper")
root.configure(fg_color="#1ab08d")



#Lables
Label0 = ctk.CTkLabel(root, text="𝗦𝗲𝗹𝗲𝗰𝘁 𝗼𝗻𝗲 𝗼𝗳 𝘁𝗵𝗲 𝘁𝗵𝗿𝗲𝗲 𝗶𝘁𝗲𝗺𝘀 𝗯𝘆 𝗰𝗹𝗶𝗰𝗸𝗶𝗻𝗴 𝗼𝗻 𝘁𝗵𝗲 𝗯𝘂𝘁𝘁𝗼𝗻 𝗮𝗻𝗱 𝗰𝗼𝗻𝗳𝗶𝗿𝗺 𝘆𝗼𝘂𝗿 𝗿𝗲𝗮𝗱𝗶𝗻𝗲𝘀𝘀 𝘃𝗶𝗮 𝗮 𝘀𝗲𝗽𝗮𝗿𝗮𝘁𝗲 𝗯𝘂𝘁𝘁𝗼𝗻", text_color="#126a8c")
Label0.grid(row=0, column=0, columnspan=3, pady=10)

Label2 = ctk.CTkLabel(root, text=f"", fg_color="#126a8c", text_color="white")
Label2.grid(row=2, column=0, columnspan=3, pady=5)

Label3 = ctk.CTkLabel(root, text="press esc to exit (or click on the cross)")
Label3.grid(row=5, column=0, columnspan=3, pady=5)



#Frames
Frame0 = ctk.CTkFrame(root, fg_color="#1ab08d", width=160, height=50)
Frame0.grid(row=3, column=0, padx=10, pady=10)

Frame1 = ctk.CTkFrame(root, fg_color="#1ab08d", width=160, height=50)
Frame1.grid(row=3, column=1, padx=10, pady=10)

Frame2 = ctk.CTkFrame(root, fg_color="#1ab08d", width=160, height=50)
Frame2.grid(row=3, column=2, padx=10, pady=10)

Frame3 = ctk.CTkFrame(root, fg_color="#126a8c", width=160, height=50)
Frame3.grid(row=1, column=0, columnspan=3, pady=5)
Label1 = ctk.CTkLabel(Frame3, text=f"Bot choice is : {bot_choice}", fg_color="#126a8c", text_color="#d9bb0f", width=50, height=10)
Label1.grid(row=1, column=0, columnspan=3, pady=5)
#Buttons
Button0 = ctk.CTkButton(root, text="ｒｏｃｋ", fg_color="#2e943b",command=click_Butoon0)
Button0.grid(row=3, column=0, padx=10, pady=10)

Button1 = ctk.CTkButton(root, text="ｓｃｉｓｓｏｒｓ",fg_color="#2e943b", command=click_Butoon1)
Button1.grid(row=3, column=1, padx=10, pady=10)

Button2 = ctk.CTkButton(root, text="ｐａｐｅｒ",fg_color="#2e943b", command=click_Butoon2)
Button2.grid(row=3, column=2, padx=10, pady=10)

Button3 = ctk.CTkButton(root, text="go",fg_color="#2e943b",command=click_Butoon3)
Button3.grid(row=4, column=0, columnspan=3, pady=20)


#hot kay
root.bind("<Escape>", exit_app)


#mainloop
root.mainloop()