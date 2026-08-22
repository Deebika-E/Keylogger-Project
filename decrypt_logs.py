from cryptography.fernet import Fernet
import os

if not os.path.exists("secret.key") or not os.path.exists("logs.enc"):
    print("❌ Required files missing")
    exit()

key = open("secret.key", "rb").read()
cipher = Fernet(key)

print("🔓 Clean Decrypted Logs:\n")

text = ""

with open("logs.enc", "rb") as f:
    for line in f:
        try:
            decrypted = cipher.decrypt(line.strip()).decode()

            key_value = decrypted.split("] ")[1]

            # Handle keys properly
            if key_value == "\n":
                text += "\n"
            elif key_value == " ":
                text += " "
            elif "Key" in key_value:
                continue
            elif key_value.startswith("\\x"):
                continue
            else:
                text += key_value

        except:
            pass

print(text)