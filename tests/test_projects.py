from models.projects import (
    Project, add_project, find_project, filter_by_supervisor
)


def test_add_project():
    projects = []
    add_project(projects, 1, "Тест", "Студент", "Препод")
    assert len(projects) == 1
    # Теперь обращаемся через точку, так как это объект
    assert projects[0].title == "Тест"


def test_find_project():
    # Создаем объект Project вместо словаря
    projects = [
        Project(1, "Умная мусорка", "Студент", "Ящун")
    ]
    result = find_project(projects, "мусорка")
    assert len(result) == 1


def test_filter_by_supervisor():
    projects = [
        Project(1, "П1", "С1", "Иванов"),
        Project(2, "П2", "С2", "Петров")
    ]
    result = filter_by_supervisor(projects, "иванов")
    assert len(result) == 1
    assert result[0].id == 1
