import random
import string

def generate_password(length, use_digits=True, use_symbols=True):
    characters = string.ascii_letters
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if not characters:
        return None

    return ''.join(random.choice(characters) for _ in range(length))

def main():
    print("=== Password Generator ===")
    try:
        length = int(input("Enter desired password length: "))
        if length <= 0:
            print("Length must be a positive number.")
            return

        digits = input("Include numbers? (y/n): ").lower() == 'y'
        symbols = input("Include symbols? (y/n): ").lower() == 'y'

        password = generate_password(length, digits, symbols)
        if password:
            print(f"\nGenerated Password: {password}")
        else:
            print("No characters selected. Cannot generate password.")

    except ValueError:
        print("Please enter a valid number.")

if __name__ == "__main__":
    main()
