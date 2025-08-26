import random
import string

def generate_password():

    print(" Secure Password Generator ")

    try:
        length = int(input("Enter the desired length for the password: "))
        if length <= 0:
            print("Password length must be a positive number. Please try again.")
            return
    except ValueError:
        print("Invalid input. Please enter a valid number for the length.")
        return
 
    characters = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(random.choice(characters) for i in range(length))

    print("\n--- Your Generated Password ---")
    print(f"🔑 Your new password is: {password}")

generate_password()