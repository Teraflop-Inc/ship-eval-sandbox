"""Tests for tasklib."""

from src.tasklib import Task, add_task, complete_task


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
