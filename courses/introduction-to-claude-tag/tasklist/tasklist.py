"""A small to-do list kept in a JSON file, used to practise Claude Tag."""

import argparse
import json
from datetime import date
from pathlib import Path

TASKS_FILE = Path("tasks.json")


def add_task(tasks, title, last_id=0, due=None):
    """Return a new list with a pending task called title at the end.

    last_id is the highest id ever given, so ids of removed tasks are not reused.
    due is an optional deadline as an ISO date string (YYYY-MM-DD).
    """
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty")
    if due is not None:
        due = date.fromisoformat(due).isoformat()
    next_id = max([last_id] + [task["id"] for task in tasks]) + 1
    return tasks + [{"id": next_id, "title": title, "done": False, "due": due}]


def list_tasks(tasks, include_done=True):
    """Return the tasks, leaving out completed ones if include_done is False."""
    return [task for task in tasks if include_done or not task["done"]]


def overdue_tasks(tasks, today):
    """Return the pending tasks whose deadline has passed on the date today."""
    return [
        task
        for task in tasks
        if not task["done"] and task.get("due") and date.fromisoformat(task["due"]) <= today
    ]


def complete_task(tasks, task_id):
    """Return a new list where the task with task_id is marked as done."""
    _find(tasks, task_id)
    return [{**task, "done": True} if task["id"] == task_id else task for task in tasks]


def remove_task(tasks, task_id):
    """Return a new list without the task with task_id."""
    _find(tasks, task_id)
    return [task for task in tasks if task["id"] != task_id]


def _find(tasks, task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise KeyError(f"No task with id {task_id}")


def load_tasks(path=TASKS_FILE):
    """Return the saved tasks and the highest id ever given."""
    data = json.loads(path.read_text()) if path.exists() else []
    if isinstance(data, list):  # format written before last_id was saved
        return data, max((task["id"] for task in data), default=0)
    return data["tasks"], data["last_id"]


def save_tasks(tasks, last_id, path=TASKS_FILE):
    last_id = max([last_id] + [task["id"] for task in tasks])
    path.write_text(json.dumps({"last_id": last_id, "tasks": tasks}, indent=2))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Manage a small to-do list.")
    commands = parser.add_subparsers(dest="command", required=True)
    add_parser = commands.add_parser("add")
    add_parser.add_argument("title")
    add_parser.add_argument("--due", help="deadline as YYYY-MM-DD")
    list_parser = commands.add_parser("list")
    list_parser.add_argument("--pending", action="store_true")
    list_parser.add_argument("--overdue", action="store_true")
    commands.add_parser("done").add_argument("id", type=int)
    commands.add_parser("remove").add_argument("id", type=int)
    args = parser.parse_args(argv)

    tasks, last_id = load_tasks()
    try:
        if args.command == "add":
            tasks = add_task(tasks, args.title, last_id, args.due)
        elif args.command == "done":
            tasks = complete_task(tasks, args.id)
        elif args.command == "remove":
            tasks = remove_task(tasks, args.id)
        else:
            if args.overdue:
                shown = overdue_tasks(tasks, date.today())
            else:
                shown = list_tasks(tasks, include_done=not args.pending)
            for task in shown:
                mark = "x" if task["done"] else " "
                due = f" (due {task['due']})" if task.get("due") else ""
                print(f"[{mark}] {task['id']}: {task['title']}{due}")
            return 0
    except (ValueError, KeyError) as error:
        parser.exit(1, f"error: {error.args[0]}\n")
    save_tasks(tasks, last_id)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
