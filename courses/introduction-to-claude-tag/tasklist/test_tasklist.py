import pytest

from tasklist import add_task, complete_task, list_tasks, remove_task


@pytest.fixture
def tasks():
    tasks = add_task([], "Write notes")
    return add_task(tasks, "Open a pull request")


def test_add_task_assigns_next_id_and_starts_pending(tasks):
    assert tasks == [
        {"id": 1, "title": "Write notes", "done": False},
        {"id": 2, "title": "Open a pull request", "done": False},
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
    assert [t["id"] for t in remove_task(tasks, 1)] == [2]


def test_remove_task_rejects_unknown_id(tasks):
    with pytest.raises(KeyError):
        remove_task(tasks, 99)
