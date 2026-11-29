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