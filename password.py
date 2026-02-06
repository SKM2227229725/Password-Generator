import string
import random

def generate_password(length=12):
    """Generate a random password of a given length."""
    if length < 4:
        raise ValueError("Password length should be at least 4 characters.")
    
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]
    
    characters = string.ascii_letters + string.digits + string.punctuation
    password += [random.choice(characters) for _ in range(length - 4)]
    
    random.shuffle(password)
    return ''.join(password)


# 🔽 THIS PART WAS MISSING
if __name__ == "__main__":
    length = int(input("Enter password length: "))
    pwd = generate_password(length)
    print("Generated password:", pwd)
