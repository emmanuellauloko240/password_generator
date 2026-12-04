
import string
import secrets


lowercase = string.ascii_lowercase
uppercase = string.ascii_uppercase
digits = string.digits
symbols = string.punctuation

all_characters = lowercase + uppercase + digits + symbols


def get_password_length():
    while True:
        try:
            password_length = int(
                input("How long do you want your password to be? ")
            )

            if password_length < 4:
                print("Password must be at least 4 characters long.")
            else:
                return password_length

        except ValueError:
            print("That's not a valid number! Try again.")


def generate_password():
    password_length = get_password_length()

    password_characters = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(digits),
        secrets.choice(symbols)
    ]

    for i in range(password_length - 4):
        password_characters.append(secrets.choice(all_characters))

    secrets.SystemRandom().shuffle(password_characters)

    password = "".join(password_characters)

    print(f"\nGenerated password: {password}")


def main():
    while True:
        generate_password()

        while True:
            again = input(
                "\nDo you want to generate another password? (y/n): "
            ).strip().lower()

            if again == "y":
                break
            elif again == "n":
                print("Goodbye!")
                return
            else:
                print("Please enter y or n.")


if __name__ == "__main__":
    main()
