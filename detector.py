import psutil

def detect_keylogger():
    suspicious = []

    for process in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            name = process.info['name'].lower()
            cmd = " ".join(process.info['cmdline']).lower()

            if "keylogger" in cmd or "keylog" in cmd:
                suspicious.append((process.info['pid'], name, cmd))

        except:
            pass

    return suspicious

def main():
    print("🔍 Smart Scanning...\n")
    found = detect_keylogger()

    if found:
        print("⚠️ Keylogger Detected:")
        for pid, name, cmd in found:
            print(f"PID: {pid}, Name: {name}")
            print(f"Command: {cmd}\n")
    else:
        print("✅ System Safe")

if __name__ == "__main__":
    main()