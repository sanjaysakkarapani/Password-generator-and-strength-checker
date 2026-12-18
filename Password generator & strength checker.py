import re
import secrets
import string

# Common passwords
common_passwords = [
    "password", "123456", "12345678", "qwerty",
    "admin", "password123", "abc123", "iloveyou",
    "welcome", "hello123", "welcome123", "abcdef",
    "admin123", "123456789", "111111", "user123",
    "abcabc", "123123", "qwerty123", "iloveyou123"
]

# Check common password
def check_common(password):
    return password.lower() in common_passwords

# Check password length
def check_length(password):
    return len(password) > 8

# Check uppercase
def check_uppercase(password):
    return bool(re.search(r"[A-Z]", password))

# Check lowercase
def check_lowercase(password):
    return bool(re.search(r"[a-z]", password))

# Check number
def check_number(password):
    return bool(re.search(r"[0-9]", password))

# Check special character
def check_special(password):
    return bool(re.search(r"[^A-Za-z0-9]", password))

# Calculate score
def calculate_score(password):
    score = 0

    if check_length(password):
        score += 2
    if check_uppercase(password):
        score += 1
    if check_lowercase(password):
        score += 1
    if check_number(password):
        score += 2
    if check_special(password):
        score += 2
    if not check_common(password):
        score += 2

    return score

# Check password strength
def check_strength(password, score):
    if not check_length(password) or check_common(password):
        return "Weak"
    elif score <= 4:
        return "Weak"
    elif score <= 7:
        return "Moderate"
    else:
        return "Strong"

# Generate random password
def generate_password():
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(characters) for _ in range(12))
    return password

# Main program
def main():
    while True:
        print("\n===== PASSWORD SECURITY TOOL =====")
        print("1. Check Password Strength")
        print("2. Generate Password")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            password = input("Enter your password: ")
            score = calculate_score(password)
            strength = check_strength(password, score)

            print("\n----- PASSWORD SECURITY REPORT -----")
            print("Score:", score, "/10")
            print("Strength:", strength)

            if check_common(password):
                print("Warning: Common password detected!")

        elif choice == "2":
            print("Generated Password:", generate_password())

        elif choice == "3":
            print("Thank you for using the tool!")
            break

        else:
            print("Invalid choice!")

# Main program execution
if __name__ == "__main__":
    main()
