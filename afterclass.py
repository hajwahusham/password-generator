import random
import string

def generate_password(length):
    # to have at least one of each required character type
    lower = random.choice(string.ascii_lowercase)
    upper = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)
    symbol = random.choice(string.punctuation)

    # to fill the rest with random choices from all characters
    all_chars = string.ascii_letters + string.digits + string.punctuation
    remaining = [random.choice(all_chars) for _ in range(length - 4)]

    # combining everything
    password_list = list(lower + upper + digit + symbol) + remaining

    # shuffling (to avoid predictable order)
    random.shuffle(password_list)

    return ''.join(password_list)


while True:
    length = int(input("\nEnter the length of the password (minimum 8, 0 to quit): "))

    if length == 0:   # exit condition
        print("Goodbye! 👋")
        break

    while length < 8:  # minimum length
        length = int(input("Please enter a number greater than or equal to 8 (or 0 to quit): "))

    password = generate_password(length)
    print("Your random password is:", password)
