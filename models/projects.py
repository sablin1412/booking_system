class Project:
    """Класс учебного проекта."""

    def __init__(
        self, proj_id: int, title: str, student: str, supervisor: str
    ) -> None:
        """Создать объект проекта."""
        self.id = proj_id
        self.title = title
        self.student = student
        self.supervisor = supervisor

    def __str__(self) -> str:
        """Вернуть строковое представление проекта."""
        return (
            f"[{self.id}] {self.title} | Студент: {self.student} | "
            f"Руковод: {self.supervisor}"
        )


def add_project(
    projects: list[Project], proj_id: int, title: str,
    student: str, supervisor: str
) -> None:
    """Создать и добавить новый объект проекта в список."""
    new_project = Project(proj_id, title, student, supervisor)
    projects.append(new_project)


def find_project(projects: list[Project], query: str) -> list[Project]:
    """Найти проекты по подстроке названия."""
    return [p for p in projects if query.lower() in p.title.lower()]


def filter_by_supervisor(
    projects: list[Project], supervisor_name: str
) -> list[Project]:
    """Отобрать проекты конкретного руководителя."""
    return [
        p for p in projects
        if supervisor_name.lower() in p.supervisor.lower()
    ]


def sort_projects_by_title(projects: list[Project]) -> list[Project]:
    """Отсортировать проекты по алфавиту."""
    return sorted(projects, key=lambda p: p.title)
