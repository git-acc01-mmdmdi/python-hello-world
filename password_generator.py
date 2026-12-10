import argparse
import secrets
import string


def generate_password(length: int) -> str:
    """Generate a cryptographically secure random password."""
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    alphabet = string.ascii_letters + string.digits + string.punctuation
    required = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation),
    ]

    remaining = [secrets.choice(alphabet) for _ in range(length - len(required))]
    password_chars = required + remaining
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a secure random password.")
    parser.add_argument(
        "-l",
        "--length",
        type=int,
        default=16,
        help="Password length (default: 16)",
    )
    args = parser.parse_args()

    try:
        print(generate_password(args.length))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
