import json
from pathlib import Path


STUDENTS = {
    "Тихолоз": ["Андрій", "Олексійович", 2005],
    "Шевченко": ["Тарас", "Григорович", 1814],
    "Косач": ["Лариса", "Петрівна", 1871],
    "Франко": ["Іван", "Якович", 1856],
    "Коцюбинський": ["Михайло", "Михайлович", 1864],
    "Довженко": ["Олександр", "Петрович", 1894],
    "Стус": ["Василь", "Семенович", 1938],
    "Костенко": ["Ліна", "Василівна", 1930],
    "Симоненко": ["Василь", "Андрійович", 1935],
    "Забужко": ["Оксана", "Стефанівна", 1960],
}


def write_students_to_json(path: Path, students: dict[str, list[object]]) -> None:
    path.write_text(
        json.dumps(students, ensure_ascii=False, indent=4),
        encoding="utf-8",
    )


def read_students_from_json(path: Path) -> dict[str, list[object]]:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    json_path = Path(__file__).parent / "students.json"

    write_students_to_json(json_path, STUDENTS)
    loaded_students = read_students_from_json(json_path)

    print("Записи з JSON-файлу:")
    for surname, data in loaded_students.items():
        name, patronymic, birth_year = data
        print(f"{surname} {name} {patronymic}, рік народження: {birth_year}")


if __name__ == "__main__":
    main()