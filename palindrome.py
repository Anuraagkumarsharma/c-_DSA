def is_palindrome(text: str) -> bool:
    """Return whether text is a palindrome, ignoring case and punctuation."""
    normalized = "".join(character.lower() for character in text if character.isalnum())
    return normalized == normalized[::-1]


def main() -> None:
    text = input("Enter a word or phrase: ")

    if is_palindrome(text):
        print(f'"{text}" is a palindrome.')
    else:
        print(f'"{text}" is not a palindrome.')


if __name__ == "__main__":
    main()
