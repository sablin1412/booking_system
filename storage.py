import json
import os
from typing import Optional

from models import Project, Stage


def load_projects(filename: str) -> list[Project]:
    """Загрузить проекты из JSON и создать объекты Project."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
            return [
                Project(p["id"], p["title"], p["student"], p["supervisor"])
                for p in data
            ]
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_projects(filename: str, projects: list[Project]) -> None:
    """Сохранить объекты Project в JSON."""
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    data = [
        {
            "id": p.id,
            "title": p.title,
            "student": p.student,
            "supervisor": p.supervisor
        }
        for p in projects
    ]
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def _find_project_by_id(
    projects: list[Project], proj_id: int
) -> Optional[Project]:
    """Найти проект по ID для связывания с этапом."""
    for p in projects:
        if p.id == proj_id:
            return p
    return None


def load_stages(filename: str, projects: list[Project]) -> list[Stage]:
    """Загрузить этапы из JSON и связать их с объектами Project."""
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            data = json.load(file)
            stages = []
            for s in data:
                project = _find_project_by_id(projects, s["project_id"])
                if project:
                    stage = Stage(s["id"], project, s["stage_name"])
                    stage.status = s.get("status", "В работе")
                    stages.append(stage)
            return stages
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_stages(filename: str, stages: list[Stage]) -> None:
    """Сохранить объекты Stage в JSON, сохраняя только ID проекта."""
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    data = [
        {
            "id": s.id,
            "project_id": s.project.id,
            "stage_name": s.stage_name,
            "status": s.status
        }
        for s in stages
    ]
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(data, file, ensure_ascii=False, indent=4)
