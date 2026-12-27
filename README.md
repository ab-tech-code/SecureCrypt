🔐 SecureCrypt – File Encryption & Decryption

SecureCrypt is a Python-based desktop security application developed by Abacha (Ab-tech-code). It provides users with a simple graphical interface for encrypting and decrypting files, monitoring password strength, and generating strong passwords.

Built with security and usability in mind, SecureCrypt brings essential file protection and password management utilities together in one application.

---

✨ Features

🔒 File Encryption

- Encrypt files using Fernet symmetric encryption.
- Supports PDF (".pdf") and text (".txt") files through the file selector.
- Protect files using a user-defined password.
- Automatically saves encrypted files with the ".encrypted" extension.

🔓 File Decryption

- Decrypt previously encrypted files.
- Requires the password used during encryption.
- Restores decrypted content into a separate output file.
- Supports optional deletion of the encrypted file after successful decryption.

🔑 Password Strength Checker

- Monitors password strength in real time as users type.
- Provides visual feedback using three levels:
  - 🔴 Weak
  - 🟡 Medium
  - 🟢 Strong

🎲 Strong Password Generator

- Generates 14-character passwords containing letters, numbers, and special characters.
- Automatically fills the password and confirmation fields.
- Includes a copy-to-clipboard feature for convenience.

🗑️ Optional File Deletion

- After successful encryption, users can choose whether to delete the original file.
- After successful decryption, users can choose whether to delete the encrypted file.
- Gives users control over retaining or removing their files.

🎨 User-Friendly Interface

- Built with Python Tkinter.
- Dark-themed graphical interface.
- Simple, step-by-step workflow.
- Designed to make file encryption and decryption accessible to everyday users.

---

🛠️ Technologies Used

Technology| Purpose
Python| Core programming language
Tkinter| Graphical user interface
Cryptography (Fernet)| File encryption and decryption
Pillow (PIL)| Image loading and display
Hashlib| SHA-256 password hashing
Base64| URL-safe encoding of derived key material
Regular Expressions| Password strength checking
Random & String| Password generation

---

📋 Requirements

Before running SecureCrypt, ensure you have:

- Python 3.8 or later.
- The "cryptography" library.
- The "Pillow" library.
- Tkinter support.
- The "Icon.png" image file used by the application.

---

🚀 Installation & Setup

1. Clone the repository

git clone https://github.com/ab-tech-code/SecureCrypt.git

2. Navigate into the project directory

cd SecureCrypt

3. Install the required dependencies

pip install cryptography Pillow

4. Ensure the required image file is available

Place "Icon.png" in the same directory as "main.py".

5. Run the application

python main.py

---

📖 How to Use SecureCrypt

Encrypting a File

1. Launch SecureCrypt.
2. Click Encrypt File to browse and select a ".txt" or ".pdf" file.
3. Enter your preferred password.
4. Confirm your password.
5. Check the password strength indicator.
6. Alternatively, generate a password using the password generator.
7. Click Encrypt.
8. After successful encryption, choose whether to delete the original file.

The encrypted file will be saved alongside the original file with an ".encrypted" extension.

Decrypting a File

1. Launch SecureCrypt.
2. Click Decrypt File.
3. Select the file with the ".encrypted" extension.
4. Enter the original encryption password.
5. Confirm the password.
6. Click Decrypt.
7. After successful decryption, choose whether to delete the encrypted file.

The decrypted file will be saved in the same directory.

Generating a Strong Password

1. Click Generate Strong Password.
2. SecureCrypt generates a 14-character password.
3. View the generated password in the popup.
4. Click Copy to Clipboard to copy it.

Important: Keep your encryption password safe. You will need the correct password to decrypt your files.

---

📁 Project Structure

SecureCrypt/
│
├── main.py          # Main application source code
├── Icon.png         # Application header image
└── README.md        # Project documentation

---

🔐 Security Notes

SecureCrypt uses Fernet authenticated symmetric encryption through the Python "cryptography" library.

However, the current implementation has some security limitations worth understanding:

- Password-derived encryption keys currently use direct SHA-256 hashing rather than a dedicated password-based key derivation function.
- The key derivation does not currently use a unique salt.
- Password generation currently uses Python's standard "random" module rather than a cryptographically secure random generator.
- The password strength checker uses basic character-composition rules and should not be considered a comprehensive password security assessment.
- The current password generator contains a generation issue that may cause the password displayed in the popup to differ from the password entered into the application fields.

Recommendation: Keep backup copies of important files and verify the application's behavior before relying on it to protect sensitive information.

---

🔮 Future Improvements

Potential improvements for future versions include:

- Stronger password-based key derivation using PBKDF2 or Scrypt.
- Cryptographically secure password generation.
- Improved password strength assessment.
- Support for additional file formats.
- Improved error handling and file management.
- Password visibility toggle.
- Improved application interface and user experience.
- Encryption progress indicators for large files.

---

👨‍💻 Developer

Ab-tech

Python Developer | Cybersecurity Enthusiast

SecureCrypt was developed as a practical cybersecurity project to explore file encryption, password security, and desktop application development using Python.

---

📜 License

No license has currently been specified for this project. See the repository's licensing information before using, modifying, or distributing the software.

---

⭐ If you find SecureCrypt interesting, consider starring the repository!

Built with Python. Designed with security in mind. 🔐