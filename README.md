# Python File Locker 🔒

A lightweight Python utility to securely encrypt and decrypt files using industry-standard **AES-GCM** encryption. 

Without the correct password, it is mathematically impossible to access the encrypted files. The program utilizes the **PBKDF2** key derivation function backed by the **SHA-256** hashing algorithm to safely stretch your password into a secure encryption key.

## How to Use It:

1. **Download** the Python file (`secure_locker.py`).
2. **Open your terminal** or command prompt and navigate to the directory where the file is saved.
3. **Run the script** by typing:
   ```bash
   python secure_locker.py
You will be prompted with a choice:

1 - Encrypt a file

2 - Decrypt a file

Enter the number of your choice into the terminal and press Enter.

Provide the full file path of the file you want to process, for example:
C:\Users\John\Desktop\docs\document.txt

Enter a strong password. (Do not lose it! There is no "forgot password" button in cryptography).

Congratulations! Your file has been processed. If you want to decrypt a locked file later, simply follow the exact same steps but select option 2.
