# ЛР9 — «База данных» на CSV: CRUD-функции над students.csv и CLI
## Задание A. Реализовать функции хранилища и CRUD (group.py)
```python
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
```

## Задание B. Реализовать CLI (cli_students.py)
```python 
import argparse
import csv
import sys
from src.lab09.group import add_student, list_students, find_students, remove_student, update_student 
from src.lab08.models import format_student, make_student

def main():
    parser = argparse.ArgumentParser(description="Данные студентов")
    parser.add_argument("--db", help="Путь CSV", default="data/lab09/students.csv")
    sub = parser.add_subparsers(dest="command", required=True)

    p1 = sub.add_parser("add", help="Добавить студента")
    p1.add_argument("--fio", dest="fio", required=True, help="ФИО")
    p1.add_argument("--birthdate", dest="birthdate", required=True, help="Дата рождения")
    p1.add_argument("--group", dest="group", required=True, help="Группа")
    p1.add_argument("--gpa", dest="gpa", required=True, help="GPA")

    p2 = sub.add_parser("list", help="Список студентов")
    p2.add_argument("--sort_by", choices=("fio", "gpa"), help="Сортировка по ФИО или GPA")

    p3 = sub.add_parser("find", help="Поиск студента")
    p3.add_argument("--q", required=True, help="Подстрока ФИО, по которой ищет")

    p4 = sub.add_parser("remove", help="Удалить студента по ФИО")
    p4.add_argument("--fio", dest="fio", required=True, help="ФИО")

    p5 = sub.add_parser("update", help="Обновить данные студента")
    p5.add_argument("--fio", dest="fio", required=True, help="ФИО")
    p5.add_argument("--gpa", dest="gpa", help="GPA")
    p5.add_argument("--group", dest="group", help="Группа")
    p5.add_argument("--birthdate", dest="birthdate", help="Дата рождения")

    args= parser.parse_args()

    try:
        if args.command == "add":
            student =  make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)
            print(f"Добавлен студент: {format_student(student)}")

        elif args.command == "list":
            students = list_students(args.db, args.sort_by)
            for student in students:
                print(format_student(student))

        elif args.command == "find":
            students = find_students(args.db, args.q)
            if students == []:
                print(f"Cтудент {args.q} не найден")
            else:
                print("Найден студент")
                for st in students:
                    print(format_student(st))

        elif args.command == "remove":
            print(f"Удалено {remove_student(args.db, args.fio)} студентов")

        elif args.command == "update":
            fields = {}
            for s in ('gpa', 'group', 'birthdate'):
                value = getattr(args, s)
                if value is not None:
                    fields[s] = value
            if not fields:
                raise ValueError('Необходимо указать хотя бы одно поле для обновления')
            found = update_student(args.db, args.fio, **fields)
            print('Запись обновлена' if found else 'Студент не найден')

    except (ValueError, KeyError, OSError, csv.Error) as error:
        print(f'Ошибка: {error}', file=sys.stderr)
        return 1
    return 0

if __name__=="__main__":
    sys.exit(main())
```


* Общий параметр --db с путём к хранилищу (по умолчанию data/lab09/students.csv)

### add 
![](https://github.com/uswqs/python_labs/blob/main/images/lab09/add_student_term.jpg?raw=true)
![](https://github.com/uswqs/python_labs/blob/main/images/lab09/add_student_csv.jpg?raw=true)

### list
![](https://github.com/uswqs/python_labs/blob/main/images/lab09/list.jpg?raw=true)

### find
![](https://github.com/uswqs/python_labs/blob/main/images/lab09/find.jpg?raw=true)

### remove
![](https://github.com/uswqs/python_labs/blob/main/images/lab09/remove_term.jpg?raw=true)
![](https://github.com/uswqs/python_labs/blob/main/images/lab09/remove_csv.jpg?raw=true)

### update
![](https://github.com/uswqs/python_labs/blob/main/images/lab09/update_term.jpg?raw=true)
![](https://github.com/uswqs/python_labs/blob/main/images/lab09/update_csv.jpg?raw=true)
![](https://github.com/uswqs/python_labs/blob/main/images/lab09/update_false_gpa.jpg?raw=true)