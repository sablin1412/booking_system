import sqlite3
from django.shortcuts import render

DB_PATH = "data/db.sqlite"


def stages_list(request):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    stages = conn.execute("""
        SELECT stages.id, stages.stage_name, stages.status,
               projects.title AS project_title
        FROM stages
        JOIN projects ON stages.project_id = projects.id
        ORDER BY stages.id;
    """).fetchall()
    conn.close()
    return render(request, "stages/stages_list.html", {"stages": stages})


def stage_detail(request, stage_id):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    stage = conn.execute("""
        SELECT stages.id, stages.stage_name, stages.status,
               projects.title AS project_title
        FROM stages
        JOIN projects ON stages.project_id = projects.id
        WHERE stages.id = ?;
    """, [stage_id]).fetchone()
    conn.close()
    return render(
        request,
        "stages/stage_detail.html",
        {"stage": stage},
        status=404 if stage is None else 200
    )
