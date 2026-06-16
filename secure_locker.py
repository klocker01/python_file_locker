import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.backends import default_backend

def derive_key(password: str, salt: bytes) ->bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600_000,
        backend=default_backend()
    )
    return kdf.derive(password.encode())

def encrypt_file(filename: str, password: str):
    if not os.path.exists(filename):
        print(f"Error: {filename} not found")
        return
    with open(filename, "rb") as f:
        data = f.read()
    
    salt = os.urandom(16)
    nonce = os.urandom(12)

    key = derive_key(password,salt)
    aesgcm = AESGCM(key)
    ciphertext = aesgcm.encrypt(nonce, data, None)

    with open(filename + ".enc", "wb") as f:
        f.write(salt + nonce + ciphertext)
    
    os.remove(filename)
    print(f"Success: {filename} encrypted securely as {filename}.enc")

def decrypt_file(filename: str, password: str):
    if not os.path.exists(filename):
        print(f"Error: {filename} not found")
        return
    with open(filename, "rb") as f:
        file_data = f.read()
    
    salt = file_data[:16]
    nonce = file_data[16:28]
    ciphertext = file_data[28:]

    key = derive_key(password,salt)
    aesgcm = AESGCM(key)
    try:
        decrypted_data = aesgcm.decrypt(nonce, ciphertext, None)
        original_filename = filename.replace(".enc","")
        with open(original_filename, "wb") as f:
            f.write(decrypted_data)
        os.remove(filename)
        print(f"Success: File decrypted back to {original_filename}")
    except Exception:
        print("Error: Decryption failed. Wrong password or corrupted file")

if __name__ == "__main__":
    print("1 - Encrypt document")
    print("2 - Decrypt document")
    choice = input("Choose option: ")
    file_path = input("File path: ")
    if os.path.exists(file_path):
        user_password = input("Enter file password: ")
        if choice == "1":
            encrypt_file(file_path, user_password)
        elif choice == "2":
            decrypt_file(file_path, user_password)
        else:
            print("Invalid choice")
    else:
        print(f"File {file_path} not found")

