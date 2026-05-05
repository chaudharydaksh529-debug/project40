import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("password strength checker")
root.geometry("400x300")
root.configure(bg="#f0f4f7")
def check_password_strength():
    password = entry_password.get()
    if len(password) < 6:
        strength = "Weak"
    elif len(password) < 12:
        strength = "Medium"
    else:
        strength = "Strong"
    label_result.config(text=f"Password Strength: {strength}")
# Password input
label_password = tk.Label(root, text="Enter Password:", background="#f0f4f7")
label_password.pack(pady=10)
entry_password = tk.Entry(root, show="*", font=("Arial", 12))
entry_password.pack(pady=5)
# Check strength button
button_check = tk.Button(root, text="Check Strength", command=check_password_strength)
button_check.pack(pady=10)
# Result label      
label_result = tk.Label(root, text="", background="#f0f4f7", font=("Arial", 12))
label_result.pack(pady=10)
root.mainloop()

    