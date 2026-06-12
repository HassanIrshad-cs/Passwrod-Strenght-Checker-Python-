import string


def check_password_strength(password):
    length = len(password)

    has_lower = any(char.islower() for char in password)
    has_upper = any(char.isupper() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_symbol = any(char in string.punctuation for char in password)

    categories_met = sum([has_lower, has_upper, has_digit, has_symbol])

    if length < 8:
        strength = "Weak"
    elif length >= 12 and categories_met == 4:
        strength = "Strong"
    elif length >= 8 and categories_met >= 3:
        strength = "Medium"
    else:
        strength = "Weak"

    suggestions = []
    if strength != "Strong":
        if length < 12:
            suggestions.append("Use at least 12 characters for a Strong rating.")
        if not has_lower:
            suggestions.append("Add a lowercase letter.")
        if not has_upper:
            suggestions.append("Add an uppercase letter.")
        if not has_digit:
            suggestions.append("Add a number.")
        if not has_symbol:
            suggestions.append("Add a symbol (e.g. !, @, #, $).")

    return strength, suggestions


def main():
    print("=== Password Strength Checker ===")
    password = input("Enter a password to check: ")

    strength, suggestions = check_password_strength(password)

    print(f"\nPassword Strength: {strength}")

    if suggestions:
        print("Suggestions to improve your password:")
        for tip in suggestions:
            print(f"  - {tip}")
    else:
        print("Great job! Your password meets all the criteria.")


if __name__ == "__main__":
    main()