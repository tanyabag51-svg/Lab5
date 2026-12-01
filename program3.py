
import json
from pathlib import Path

students = {
    "Багінська": ["Тетяна", "Юріївна", 2008],
    "Дзюмак": ["Анна", "Олександрівна", 2007],
    "Карлашенко": ["Вероніка", "Андріївна", 2008],
    "Калантарян": ["Софія", "Анатоліївна", 2006],
    "Кравченко": ["Анна", "Миколаївна", 2006],
    "Плотніченко": ["Максим", "Андрійович", 2007],
    "Поліщук": ["Олена", "Михайлівна", 2007],
    "Шевчук": ["Вікторія", "Юріївна", 2008],
    "Мороз": ["Артем", "Володимирович", 2006]
}

path = Path(__file__).with_name("students.json")

with open(path, "w", encoding="utf-8") as file:
    json.dump(students, file, ensure_ascii=False, indent=4)

print("Дані успішно записано у students.json")

with open(path, "r", encoding="utf-8") as file:
    data = json.load(file)

print("\nСписок студентів:")

for surname, info in data.items():
    print(f"{surname} {info[0]} {info[1]}, {info[2]} рік народження")

