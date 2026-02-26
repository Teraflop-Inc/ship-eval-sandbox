"""A small task management library."""

from dataclasses import dataclass


@dataclass
class Task:
    title: str
    done: bool = False
    priority: int = 3  # 1=high, 2=medium, 3=low


def add_task(tasks: list[Task], title: str, priority: int = 3) -> Task:
    """Add a new task to the list and return it."""
    task = Task(title=title, priority=priority)
    tasks.append(task)
    return task


def complete_task(tasks: list[Task], title: str) -> bool:
    """Mark a task as done by title. Returns True if found, False otherwise."""
    for task in tasks:
        if task.title == title:
            task.done = True
            return True
    return False
