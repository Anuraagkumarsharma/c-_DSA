def reverse_string(text: str) -> str:
    """Return text with its characters in reverse order."""
    return text[::-1]


def main() -> None:
    text = input("Enter a string: ")
    print("Reversed string:", reverse_string(text))


if __name__ == "__main__":
    main()
