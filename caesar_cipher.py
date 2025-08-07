def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)

# Main Program
print("🔐 Caesar Cipher Encryption & Decryption 🔐")
message = input("Enter your message: ")
shift_value = int(input("Enter shift value (number): "))

encrypted = encrypt(message, shift_value)
print(f"\n🔒 Encrypted message: {encrypted}")

decrypted = decrypt(encrypted, shift_value)
print(f"🔓 Decrypted message: {decrypted}")
