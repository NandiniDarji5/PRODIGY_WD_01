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
def main():
    print("=== Caesar Cipher ===")
    choice = input("Type 'e' to Encrypt or 'd' to Decrypt: ").lower()
    message = input("Enter your message: ")
    
    while True:
        try:
            shift = int(input("Enter shift value (0-25): "))
            if 0 <= shift <= 25:
                break
            else:
                print("Please enter a number between 0 and 25.")
        except ValueError:
            print("Invalid input. Enter a valid number.")

    if choice == 'e':
        encrypted = encrypt(message, shift)
        print("Encrypted Message:", encrypted)
    elif choice == 'd':
        decrypted = decrypt(message, shift)
        print("Decrypted Message:", decrypted)
    else:
        print("Invalid option! Use 'e' or 'd'.")

if __name__ == "__main__":
    main()
