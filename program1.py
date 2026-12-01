
import re
from pathlib import Path

alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюяabcdefghijklmnopqrstuvwxyz"

def sort_key(word):
    return [
        alphabet.index(char) if char in alphabet else len(alphabet)
        for char in word.lower()
    ]

path = Path(__file__).with_name("text.txt")
text = path.read_text(encoding="utf-8")

print("Початковий текст:")
print(text)

words = re.findall(r"[а-яА-ЯіїєґІЇЄҐa-zA-Z]+", text)

sorted_words = sorted(words, key=sort_key)

print("\nВідсортований текст:")
print(" ".join(sorted_words))

