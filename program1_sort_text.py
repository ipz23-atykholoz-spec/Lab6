from pathlib import Path
import re


UKRAINIAN_ALPHABET = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
LATIN_ALPHABET = "abcdefghijklmnopqrstuvwxyz"

UKRAINIAN_ORDER = {letter: index for index, letter in enumerate(UKRAINIAN_ALPHABET)}
LATIN_ORDER = {letter: index for index, letter in enumerate(LATIN_ALPHABET)}


def letter_key(char: str) -> tuple[int, int, str]:
    lower_char = char.casefold()

    if lower_char in UKRAINIAN_ORDER:
        return (0, UKRAINIAN_ORDER[lower_char], lower_char)
    if lower_char in LATIN_ORDER:
        return (1, LATIN_ORDER[lower_char], lower_char)
    if lower_char == "_":
        return (2, 0, lower_char)
    if lower_char in ("'", "’"):
        return (2, 1, lower_char)

    return (3, ord(lower_char), lower_char)


def ukrainian_latin_sort_key(word: str) -> tuple[list[tuple[int, int, str]], str]:
    return ([letter_key(char) for char in word], word.casefold())


def sort_words(text: str) -> list[str]:
    words = re.findall(r"[A-Za-zА-Яа-яІіЇїЄєҐґ_'’]+", text)
    return sorted(words, key=ukrainian_latin_sort_key)


def main() -> None:
    text_path = Path(__file__).parent / "data" / "text.txt"
    text = text_path.read_text(encoding="utf-8")

    print("Початковий текст:")
    print(text)

    sorted_words = sort_words(text)

    print("\nВідсортовані слова:")
    print(sorted_words)


if __name__ == "__main__":
    main()