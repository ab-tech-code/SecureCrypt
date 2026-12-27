# main.py
import os
import hashlib
import base64
from tkinter import *
from tkinter import filedialog, messagebox
import tkinter as tk
from tkinter import Frame, Label, Button, Entry, LEFT
from PIL import Image, ImageTk
from cryptography.fernet import Fernet
import re 
import random
import string

try:
    from ctypes import windll
    windll.shcore.SetProcessDpiAwareness(1)
except:
    pass

# GUI Window Setup 
window = tk.Tk()
window.title("SecureCrypt - File Encryptor & Decryptor")
window.geometry("700x520")
window.configure(bg="#1e1e2f")
window.resizable(True, True)

# Header Image
header_img = Image.open("Icon.png").resize((100, 50))
header_photo = ImageTk.PhotoImage(header_img)
image_label = tk.Label(window, image=header_photo, bg="#1e1e2f")
image_label.image = header_photo
image_label.pack(pady=(10, 5))

# App Name 
Label(window, text="🔐 SecureCrypt", font=("Helvetica", 20, "bold"),
      fg="#00f0ff", bg="#1e1e2f").pack()
Label(window, text="By Ab-tech", font=("Helvetica", 12),
      fg="#cccccc", bg="#1e1e2f").pack(pady=(0, 15))

file_path = ""  # Global file path

#  Derive a Fernet key from password using SHA-256 
def derive_key(password):
    sha = hashlib.sha256(password.encode()).digest()
    return base64.urlsafe_b64encode(sha)

# Browse File Based on Mode 
def browse_file(mode="encrypt"):
    global file_path
    if mode == "encrypt":
        filetypes = [("Text and PDF Files", "*.txt *.pdf")]
    else:
        filetypes = [("Encrypted Files", "*.encrypted")]

    file_path = filedialog.askopenfilename(
        filetypes=filetypes,
        title=f"Select File to {mode.capitalize()}"
    )

    if file_path:
        file_label.config(text=f"Selected: {os.path.basename(file_path)}")

# Encrypt File 
def encrypt_file():
    password = password_entry.get()
    confirm = confirm_entry.get()

    if password != confirm:
        messagebox.showerror("Error", "Passwords do not match!")
        return

    if not file_path:
        messagebox.showerror("Error", "Please select a file to encrypt!")
        return

    try:
        key = derive_key(password)
        fernet = Fernet(key)

        with open(file_path, 'rb') as f:
            original = f.read()

        encrypted = fernet.encrypt(original)

        output_path = file_path + ".encrypted"

        with open(output_path, 'wb') as f:
            f.write(encrypted)

        delete = messagebox.askyesno("Delete Original?", "Encryption successful!\nDo you want to delete the original file?")
        if delete:
            os.remove(file_path)

        messagebox.showinfo("Success", f"Encrypted file saved as:\n{output_path}")

    except Exception as e:
        messagebox.showerror("Error", f"Encryption failed:\n{str(e)}")

# Decrypt File 
def decrypt_file():
    password = password_entry.get()
    confirm = confirm_entry.get()

    if password != confirm:
        messagebox.showerror("Error", "Passwords do not match!")
        return

    if not file_path:
        messagebox.showerror("Error", "Please select a file to decrypt!")
        return

    try:
        key = derive_key(password)
        fernet = Fernet(key)

        with open(file_path, 'rb') as f:
            encrypted_data = f.read()

        decrypted = fernet.decrypt(encrypted_data)

        if file_path.endswith(".encrypted"):
            original_path = file_path[:-10]
            base, ext = os.path.splitext(original_path)
            output_path = f"{base}_decrypted{ext}"
        else:
            output_path = os.path.join(os.path.dirname(file_path), "decrypted_file")

        with open(output_path, 'wb') as f:
            f.write(decrypted)

        delete = messagebox.askyesno("Delete Encrypted?", "Decryption successful!\nDo you want to delete the encrypted file?")
        if delete:
            os.remove(file_path)

        messagebox.showinfo("Success", f"Decrypted file saved as:\n{output_path}")

    except Exception as e:
        messagebox.showerror("Error", f"Decryption failed:\n{str(e)}")

# Password Strength Checker 
def check_strength(event=None):
    password = password_entry.get()
    if len(password) < 6:
        strength_label.config(text="🔴 Weak", fg="red")
    elif re.fullmatch(r'[A-Za-z0-9]{8,}', password):
        strength_label.config(text="🟡 Medium", fg="orange")
    elif re.search(r"[A-Z]", password) and re.search(r"[a-z]", password) and \
         re.search(r"[0-9]", password) and re.search(r"[^A-Za-z0-9]", password) and len(password) >= 10:
        strength_label.config(text="🟢 Strong", fg="green")
    else:
        strength_label.config(text="🟡 Medium", fg="orange")

def generate_strong_password():
    length = 14
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))

    # Fill both fields
    password_entry.delete(0, END)
    confirm_entry.delete(0, END)
    password_entry.insert(0, password)
    confirm_entry.insert(0, password)

    check_strength()

    # Show popup with password & copy button
    def copy_to_clipboard():
        window.clipboard_clear()
        window.clipboard_append(password)
        window.update()
        messagebox.showinfo("Copied", "Password copied to clipboard!")

    top = Toplevel(window)
    top.title("Generated Password")
    top.geometry("420x260")
    top.configure(bg="#1e1e2f")

    Label(top, text="Generated Strong Password:", font=("Helvetica", 12, "bold"),
          bg="#1e1e2f", fg="#ffffff").pack(pady=(15, 5))

    pw_label = Entry(top, width=35, font=("Courier", 12))
    pw_label.insert(0, password)
    pw_label.configure(state="readonly")
    pw_label.pack()

    Button(top, text="📋 Copy to Clipboard", command=copy_to_clipboard,
           bg="#00bfff", fg="white").pack(pady=(10, 5))

    Label(top, text="⚠️ Save this password somewhere safe!\nYou’ll need it to decrypt your files.",
          font=("Helvetica", 10), bg="#1e1e2f", fg="#ffcc00").pack()


    length = 14
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))

    # Update fields
    password_entry.delete(0, END)
    confirm_entry.delete(0, END)
    password_entry.insert(0, password)
    confirm_entry.insert(0, password)

    check_strength()  # Update strength label

# Layout
# Step 1: File Selection 
Label(window, text="Step 1: Select a File", font=("Helvetica", 12, "bold"),
      fg="#ffffff", bg="#1e1e2f").pack()

file_frame = Frame(window, bg="#1e1e2f")
file_frame.pack(pady=5)

Button(file_frame, text="Encrypt File", command=lambda: browse_file("encrypt"),
       bg="#228b22", fg="#ffffff", width=12).pack(side=LEFT, padx=10)
Button(file_frame, text="Decrypt File", command=lambda: browse_file("decrypt"),
       bg="#ff4c4c", fg="#ffffff", width=12).pack(side=LEFT)

file_label = Label(window, text="No file selected", fg="#aaaaaa", bg="#1e1e2f")
file_label.pack(pady=5)

# Step 2: Password Input 
Label(window, text="Step 2: Enter and Confirm Password", font=("Helvetica", 12, "bold"),
      fg="#ffffff", bg="#1e1e2f").pack(pady=(15, 5))

Label(window, text="Enter Password:", fg="#dddddd", bg="#1e1e2f").pack()
password_entry = Entry(window, show="*", width=40)
password_entry.pack()

# Password Strength Label
strength_label = Label(window, text="Strength: Unknown", fg="#888888", bg="#1e1e2f")
strength_label.pack()

# Bind to key release for real-time strength checking
password_entry.bind("<KeyRelease>", check_strength)

Label(window, text="Confirm Password:", fg="#dddddd", bg="#1e1e2f").pack()
confirm_entry = Entry(window, show="*", width=40)
confirm_entry.pack()

# 🎲 Generate Strong Password Button
Button(window, text="🎲 Generate Strong Password", command=generate_strong_password,
       bg="#444444", fg="white", width=25).pack(pady=(5, 10))


# Step 3: Action Buttons
Label(window, text="Step 3: Encrypt or Decrypt", font=("Helvetica", 12, "bold"),
      fg="#ffffff", bg="#1e1e2f").pack(pady=15)

Button(window, text="🔒 Encrypt", command=encrypt_file, bg="#228b22", fg="white", width=20).pack(pady=5)
Button(window, text="🔓 Decrypt", command=decrypt_file, bg="#b22222", fg="white", width=20).pack(pady=5)

# Launch GUI
# Run App
window.mainloop()
