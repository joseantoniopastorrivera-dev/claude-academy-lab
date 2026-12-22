import json

import pytest

from datetime import date

from tasklist import (
    add_task,
    complete_task,
    list_tasks,
    load_tasks,
    main,
    overdue_tasks,
    remove_task,
)


@pytest.fixture
def tasks():
    tasks = add_task([], "Write notes")
    return add_task(tasks, "Open a pull request")


def test_add_task_assigns_next_id_and_starts_pending(tasks):
    assert tasks == [
        {"id": 1, "title": "Write notes", "done": False, "due": None},
        {"id": 2, "title": "Open a pull request", "done": False, "due": None},
    ]


def test_add_task_strips_title():
    assert add_task([], "  Review  ")[0]["title"] == "Review"


def test_add_task_rejects_empty_title():
    with pytest.raises(ValueError):
        add_task([], "   ")


def test_add_task_does_not_change_input(tasks):
    add_task(tasks, "Another")
    assert len(tasks) == 2


def test_add_task_uses_highest_id_plus_one(tasks):
    tasks = remove_task(tasks, 1)
    assert add_task(tasks, "Next")[-1]["id"] == 3


def test_list_tasks_hides_done_when_asked(tasks):
    tasks = complete_task(tasks, 1)
    assert [t["id"] for t in list_tasks(tasks)] == [1, 2]
    assert [t["id"] for t in list_tasks(tasks, include_done=False)] == [2]


def test_complete_task_marks_only_that_task(tasks):
    tasks = complete_task(tasks, 2)
    assert [t["done"] for t in tasks] == [False, True]


def test_complete_task_rejects_unknown_id(tasks):
    with pytest.raises(KeyError):
        complete_task(tasks, 99)


def test_remove_task_drops_that_task(tasks):
    assert [t["id"] for t in remove_task(tasks, 1)] == [1]


def test_remove_task_rejects_unknown_id(tasks):
    with pytest.raises(KeyError):
        remove_task(tasks, 99)


def test_add_after_removing_last_task_does_not_reuse_its_id(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    for argv in (["add", "First"], ["add", "Second"], ["remove", "2"], ["add", "Third"]):
        main(argv)
    main(["list"])
    assert capsys.readouterr().out == "[ ] 1: First\n[ ] 3: Third\n"


def test_load_tasks_reads_old_list_format(tmp_path):
    path = tmp_path / "tasks.json"
    path.write_text(json.dumps([{"id": 4, "title": "Old", "done": False}]))
    assert load_tasks(path) == ([{"id": 4, "title": "Old", "done": False}], 4)


def test_add_task_stores_due_date():
    assert add_task([], "Submit", due="2026-12-31")[0]["due"] == "2026-12-31"


def test_add_task_rejects_invalid_due_date():
    with pytest.raises(ValueError):
        add_task([], "Submit", due="31/12/2026")


def test_overdue_tasks_returns_pending_tasks_past_their_deadline():
    tasks = add_task([], "Late", due="2026-12-01")
    tasks = add_task(tasks, "Later", due="2027-01-15")
    tasks = add_task(tasks, "No deadline")
    assert [t["title"] for t in overdue_tasks(tasks, date(2026, 12, 21))] == ["Late"]


def test_overdue_tasks_skips_done_tasks():
    tasks = complete_task(add_task([], "Late", due="2026-12-01"), 1)
    assert overdue_tasks(tasks, date(2026, 12, 21)) == []


def test_overdue_tasks_skips_tasks_due_today():
    tasks = add_task([], "Due today", due="2026-12-21")
    assert overdue_tasks(tasks, date(2026, 12, 21)) == []
