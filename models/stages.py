from typing import Optional
from .projects import Project


class Stage:
    """Класс этапа выполнения проекта."""

    def __init__(
        self, stage_id: int, project: Project, stage_name: str
    ) -> None:
        """Создать объект этапа."""
        self.id = stage_id
        self.project = project
        self.stage_name = stage_name
        self.status = "В работе"

    def complete(self) -> None:
        """Отметить этап как завершенный."""
        self.status = "Завершено"

    def __str__(self) -> str:
        """Вернуть строковое представление этапа."""
        return (
            f"[{self.id}] Проект: {self.project.title} | "
            f"Этап: {self.stage_name} | Статус: {self.status}"
        )


def is_stage_exists(
    stages: list[Stage], project: Project, stage_name: str
) -> bool:
    """Проверить, существует ли уже такой этап у проекта."""
    for s in stages:
        if s.project.id == project.id and s.stage_name == stage_name:
            return True
    return False


def add_stage(
    stages: list[Stage], stage_id: int, project: Project, stage_name: str
) -> Optional[Stage]:
    """Создать и добавить новый этап проекту."""
    if not is_stage_exists(stages, project, stage_name):
        new_stage = Stage(stage_id, project, stage_name)
        stages.append(new_stage)
        return new_stage
    return None


def complete_stage_by_id(stages: list[Stage], stage_id: int) -> bool:
    """Найти этап по ID и вызвать его метод complete()."""
    for s in stages:
        if s.id == stage_id:
            s.complete()
            return True
    return False
