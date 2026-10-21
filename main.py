from models.projects import add_project, find_project, sort_projects_by_title
from models.stages import add_stage, complete_stage_by_id
from storage import load_projects, save_projects, load_stages, save_stages
from utils import input_int


def show_projects(projects: list) -> None:
    """Вывести список проектов."""
    print("\n--- Список проектов ---")
    for p in projects:
        print(p)


def show_stages(stages: list) -> None:
    """Вывести список этапов."""
    print("\n--- Список этапов ---")
    for s in stages:
        print(s)


def main() -> None:
    """Точка запуска приложения."""
    projects = load_projects('data/projects.json')
    stages = load_stages('data/stages.json', projects)

    while True:
        print("\n=== Сервис учета учебных проектов ===")
        print("1. Показать все проекты (по алфавиту)")
        print("2. Найти проект по названию")
        print("3. Добавить новый проект")
        print("4. Показать все этапы")
        print("5. Добавить этап проекту")
        print("6. Завершить этап")
        print("0. Выход и сохранение")

        choice = input_int("Выберите действие: ")

        if choice == 1:
            show_projects(sort_projects_by_title(projects))
        elif choice == 2:
            q = input("Введите часть названия: ")
            show_projects(find_project(projects, q))
        elif choice == 3:
            p_id = input_int("ID проекта: ")
            title = input("Название: ")
            student = input("ФИО студента: ")
            supervisor = input("ФИО руководителя: ")
            add_project(projects, p_id, title, student, supervisor)
            print("Проект успешно добавлен.")
        elif choice == 4:
            show_stages(stages)
        elif choice == 5:
            s_id = input_int("ID этапа: ")
            p_id = input_int("ID проекта: ")
            name = input("Название этапа: ")

            project = None
            for p in projects:
                if p.id == p_id:
                    project = p
                    break

            if project:
                if add_stage(stages, s_id, project, name):
                    print("Этап добавлен.")
                else:
                    print("Такой этап уже существует.")
            else:
                print("Проект с таким ID не найден.")

        elif choice == 6:
            s_id = input_int("ID этапа для завершения: ")
            if complete_stage_by_id(stages, s_id):
                print("Статус этапа изменен на 'Завершено'.")
            else:
                print("Этап с таким ID не найден.")
        elif choice == 0:
            save_projects('data/projects.json', projects)
            save_stages('data/stages.json', stages)
            print("Данные сохранены. Работа завершена.")
            break
        else:
            print("Неверный пункт меню.")


if __name__ == "__main__":
    main()
