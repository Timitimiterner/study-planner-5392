"""Прототип модуля фильтрации и сортировки учебных задач StudyPlanner."""

from datetime import date
import json
from pathlib import Path

TASKS_FILE = Path(__file__).parent / "tasks.json"


def load_tasks(path: Path = TASKS_FILE) -> list[dict]:
    """Загружает список учебных задач из JSON-файла."""
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def get_active_tasks(tasks: list[dict]) -> list[dict]:
    """Возвращает незавершённые задачи, отсортированные по ближайшему дедлайну."""
    active = [task for task in tasks if task.get("status") != "done"]
    return sorted(active, key=lambda item: item["deadline"])


def format_task(task: dict, today: date) -> str:
    """Форматирует строку задачи с пометкой просроченного дедлайна."""
    deadline = date.fromisoformat(task["deadline"])
    overdue_mark = " [ПРОСРОЧЕНО]" if deadline < today else ""
    return (
        f"[{task['deadline']}] ({task['priority'].upper()}) "
        f"{task['subject']} — {task['title']} "
        f"(статус: {task['status']}){overdue_mark}"
    )


def main() -> None:
    today = date.today()
    tasks = load_tasks()
    active_tasks = get_active_tasks(tasks)

    print(f"Активные учебные задачи на {today.isoformat()} (всего: {len(active_tasks)}):")
    print("-" * 72)
    for task in active_tasks:
        print(format_task(task, today))


if __name__ == "__main__":
    main()
