
from urllib.parse import unquote
import pyperclip

url = input("Введіть закодоване посилання: ")

decoded_url = unquote(url)

print("\nДекодоване посилання:")
print(decoded_url)

pyperclip.copy(decoded_url)

print("\nПосилання скопійовано в буфер обміну!")

