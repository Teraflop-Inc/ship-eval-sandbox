"""Tests for tasklib."""

from src.tasklib import Task, add_task, complete_task, get_pending_tasks, search_tasks


def test_add_task():
    tasks = []
    t = add_task(tasks, "Buy groceries", priority=2)
    assert len(tasks) == 1
    assert t.title == "Buy groceries"
    assert t.priority == 2
    assert t.done is False


def test_add_task_default_priority():
    tasks = []
    t = add_task(tasks, "Do laundry")
    assert t.priority == 3


def test_complete_task():
    tasks = [Task("Write report")]
    assert complete_task(tasks, "Write report") is True
    assert tasks[0].done is True


def test_complete_task_not_found():
    tasks = [Task("Write report")]
    assert complete_task(tasks, "Nonexistent") is False
    assert tasks[0].done is False


def test_get_pending_tasks_filters_done():
    tasks = [Task("A", done=True), Task("B", done=False)]
    result = get_pending_tasks(tasks)
    assert len(result) == 1
    assert result[0].title == "B"


def test_get_pending_tasks_sorts_by_priority():
    tasks = [Task("Low", priority=3), Task("High", priority=1), Task("Med", priority=2)]
    result = get_pending_tasks(tasks)
    assert [t.priority for t in result] == [1, 2, 3]


def test_search_tasks_case_insensitive():
    tasks = [Task("Buy Groceries"), Task("Do Laundry")]
    result = search_tasks(tasks, "buy")
    assert len(result) == 1
    assert result[0].title == "Buy Groceries"


def test_search_tasks_no_match():
    tasks = [Task("Buy Groceries")]
    result = search_tasks(tasks, "workout")
    assert len(result) == 0
