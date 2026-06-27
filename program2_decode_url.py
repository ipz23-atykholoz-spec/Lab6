from urllib.parse import unquote

import pyperclip


DEFAULT_URL = (
    "https://uk.wikipedia.org/wiki/"
    "%D0%A3%D0%BA%D1%80%D0%B0%D1%97%D0%BD%D1%81%D1%8C"
    "%D0%BA%D0%B0_%D0%BC%D0%BE%D0%B2%D0%B0"
)


def decode_url(encoded_url: str) -> str:
    return unquote(encoded_url, encoding="utf-8")


def main() -> None:
    user_input = input(
        "Введіть закодоване інтернет-посилання "
        "(Enter - приклад з лабораторної): "
    ).strip()

    encoded_url = user_input or DEFAULT_URL
    decoded_url = decode_url(encoded_url)

    print("Декодоване посилання:")
    print(decoded_url)

    pyperclip.copy(decoded_url)
    print("Посилання скопійовано в буфер обміну.")


if __name__ == "__main__":
    main()