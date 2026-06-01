import customtkinter as ctk
from tkinter import END

from chatbot import get_bot_response
from voice import speak


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


# Main Window
root = ctk.CTk()

root.title("FunFusion AI Assistant")
root.geometry("1000x700")


# Sidebar
sidebar = ctk.CTkFrame(root, width=200, corner_radius=0)
sidebar.pack(side="left", fill="y")


logo = ctk.CTkLabel(
    sidebar,
    text="FunFusion AI",
    font=("Arial", 24, "bold")
)


logo.pack(pady=30)


buttons = [
    "Entertainment",
    "Mood Support",
    "Quiz",
    "Games"
]


for btn in buttons:

    b = ctk.CTkButton(sidebar, text=btn)

    b.pack(pady=10, padx=20, fill="x")


# Main Chat Area
main_frame = ctk.CTkFrame(root)

main_frame.pack(side="right", expand=True, fill="both")


chat_title = ctk.CTkLabel(
    main_frame,
    text="FunFusion AI Assistant",
    font=("Arial", 28, "bold")
)

chat_title.pack(pady=20)


chat_box = ctk.CTkTextbox(
    main_frame,
    width=700,
    height=450,
    font=("Arial", 15)
)

chat_box.pack(padx=20, pady=20)

chat_box.insert(END, "Bot: Hello! I am FunFusion AI Assistant.\n\n")


# Bottom Input Area
bottom_frame = ctk.CTkFrame(main_frame)

bottom_frame.pack(pady=10)


user_input = ctk.CTkEntry(
    bottom_frame,
    width=500,
    height=40,
    placeholder_text="Type your message..."
)

user_input.grid(row=0, column=0, padx=10)


# Send Message Function
def send_message():

    message = user_input.get()

    if message.strip() == "":
        return

    chat_box.insert(END, f"You: {message}\n\n")

    response = get_bot_response(message)

    chat_box.insert(END, f"Bot: {response}\n\n")

    speak(response)

    user_input.delete(0, END)


# Send Button
send_btn = ctk.CTkButton(
    bottom_frame,
    text="Send",
    command=send_message,
    width=100,
    height=40
)

send_btn.grid(row=0, column=1, padx=10)


# Clear Chat
def clear_chat():
    chat_box.delete("1.0", END)


clear_btn = ctk.CTkButton(
    main_frame,
    text="Clear Chat",
    command=clear_chat,
    fg_color="red"
)

clear_btn.pack(pady=10)


root.mainloop()