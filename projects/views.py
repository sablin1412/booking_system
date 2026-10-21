import sqlite3
from django.shortcuts import render

DB_PATH = "data/db.sqlite"


def projects_list(request):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    projects = conn.execute(
        "SELECT id, title, student, supervisor FROM projects ORDER BY title;"
    ).fetchall()
    conn.close()
    return render(
        request, "projects/projects_list.html", {"projects": projects}
    )


def project_detail(request, project_id):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    project = conn.execute(
        "SELECT id, title, student, supervisor FROM projects WHERE id = ?;",
        [project_id]
    ).fetchone()
    conn.close()
    return render(
        request,
        "projects/project_detail.html",
        {"project": project},
        status=404 if project is None else 200
    )
