import csv
from pathlib import Path
from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

HEADER = STUDENT_FIELDS

def ensure_storage(path: str | Path) -> None:
    """создает файл с заголовком, если его ещё нет"""
    path = Path(path)
    if not path.exists():
        with path.open("w", newline = "" , encoding = "utf-8") as f:
            w = csv.DictWriter(f, fieldnames = HEADER)
            w.writeheader()


def load_students(path: str | Path) -> list[dict]:
    """читает все записи из CSV"""
    path = Path(path)
    rows = []
    
    with path.open("r", newline="", encoding = "utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != list(HEADER):
            raise ValueError("Заголовок отсутствует")
        data = list(reader)

        for student in data:
            if len(student) > 4:
                raise ValueError("Лишние колонки")
            rows.append(student_from_dict(student))
    
    return rows


def save_students(path: str | Path, students: list[dict]) -> None:
    """перезаписывает файл целиком, валидируя данные на входе"""
    for student in students:
        validate_student(student)
    path = Path(path)
    with path.open("w", newline = "" , encoding = "utf-8") as f:
        w = csv.DictWriter(f, fieldnames = HEADER)
        w.writeheader()
        w.writerows(students)


def add_student(path: str | Path, student: dict) -> None:
    """Добавляет студента, если его еще нет"""
    validate_student(student)
    student = student_from_dict(student)  

    path = Path(path)
    students = load_students(path)

    for st in students:
        if student["fio"] == st["fio"]:
            raise ValueError("Студент с таким ФИО уже существует")

    students.append(student)
    save_students(path, students)

def list_students(path: str | Path, sort_by=None) -> list[dict]:
    """Необязательная сортировка по ФИО или GPA"""
    path = Path(path)
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError("Неверное значение sort_by, должно быть в (None, 'fio', 'gpa')")
    students = load_students(path)
    if sort_by is None:
        return students
    sorted_students = sorted(students, key=lambda s: s[sort_by])
    return sorted_students


def find_students(path: str | Path, substr: str) -> list[dict]:
    """Поиск по ФИО без учета регистра"""
    rows = load_students(path)
    return [r for r in rows if substr.casefold().replace("ё","е") in r["fio"].casefold().replace("ё","е")]


def remove_student(path: str | Path, fio: str) -> int:
    """Удаляет все записи с таким fio, возвращает количество удалённых"""
    rows = load_students(path)
    new_rows = [r for r in rows if r["fio"] != fio]
    save_students(path, new_rows)
    return len(rows) - len(new_rows)


def update_student(path: str | Path, fio: str, **fields) -> bool:
    """Обновляет поля первой записи с таким ФИО"""
    rows = load_students(path)
    for field in fields:
        if field not in HEADER:
            raise KeyError(f"Такого параметра нет {field}")
    replaced = False
    for row in rows:
        if fio == row["fio"]:
            for field in fields:
                row[field] = fields[field]
            validate_student(row)
            replaced = True
            break
    if replaced:
        save_students(path, rows)
    return replaced