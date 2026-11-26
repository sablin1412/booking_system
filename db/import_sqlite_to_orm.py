import os
import sqlite3
import sys
from pathlib import Path
import django
from django.db import transaction

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))
SOURCE_DB = BASE_DIR / "data" / "db.sqlite"

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "roomly.settings")
django.setup()


def main():
    from projects.models import Project
    from stages.models import Stage

    if not SOURCE_DB.exists():
        raise FileNotFoundError(f"Исходная база не найдена: {SOURCE_DB}")

    with sqlite3.connect(SOURCE_DB) as conn:
        conn.row_factory = sqlite3.Row
        projects = conn.execute(
            "SELECT id, title, student, supervisor FROM projects ORDER BY id"
        ).fetchall()
        stages = conn.execute(
            "SELECT id, project_id, stage_name, status "
            "FROM stages ORDER BY id"
        ).fetchall()

    with transaction.atomic():
        for row in projects:
            Project.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "title": row["title"],
                    "student": row["student"],
                    "supervisor": row["supervisor"],
                },
            )
        for row in stages:
            Stage.objects.update_or_create(
                pk=row["id"],
                defaults={
                    "project_id": row["project_id"],
                    "stage_name": row["stage_name"],
                    "status": row["status"],
                },
            )

    print("Перенос данных завершён.")
    print(f"Проектов: {Project.objects.count()}")
    print(f"Этапов: {Stage.objects.count()}")


if __name__ == "__main__":
    main()