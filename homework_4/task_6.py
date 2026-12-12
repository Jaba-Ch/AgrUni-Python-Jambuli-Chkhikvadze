rows = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]

encrypt_map = {}
decrypt_map = {}

for row in rows:
    for i, ch in enumerate(row):
        encrypt_map[ch] = row[(i + 1) % len(row)]
        decrypt_map[ch] = row[(i - 1) % len(row)]

def encrypt(text):
    result = ""
    for ch in text:
        result += encrypt_map.get(ch, ch)
    return result

def decrypt(text):
    result = ""
    for ch in text:
        result += decrypt_map.get(ch, ch)
    return result

if __name__ == "__main__":
    while True:
        action = input("Enter action (e/d): ").strip().lower()
        if action in ("e", "d"):
            break
        print("Please enter e or d.")

    text = input("Enter text: ")

    if action == "e":
        print(encrypt(text))
    else:
        print(decrypt(text))