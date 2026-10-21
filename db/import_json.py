import json
from db.database import get_connection

PROJECTS_FILE = "data/projects.json"
STAGES_FILE = "data/stages.json"


def load_json(filename):
    try:
        with open(filename, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def import_projects(conn):
    projects = load_json(PROJECTS_FILE)
    conn.executemany(
        "INSERT INTO projects (id, title, student, supervisor) "
        "VALUES (?, ?, ?, ?)",
        [(p["id"], p["title"], p["student"], p["supervisor"])
         for p in projects]
    )


def import_stages(conn):
    stages = load_json(STAGES_FILE)
    conn.executemany(
        "INSERT INTO stages (id, project_id, stage_name, status) "
        "VALUES (?, ?, ?, ?)",
        [(s["id"], s["project_id"], s["stage_name"],
          s.get("status", "В работе")) for s in stages]
    )


def main():
    conn = get_connection()
    try:
        import_projects(conn)
        import_stages(conn)
        conn.commit()
        print("Данные успешно импортированы в SQLite.")
    except Exception as e:
        conn.rollback()
        print(f"Ошибка импорта: {e}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
