"""
Core Todo App models and business logic.

This module contains:
- Task dataclass with all fields for Basic, Intermediate, and Advanced features
- TodoManager class with full CRUD plus search, filter, sort, and recurring task support
"""

from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional, List
from utils import (
    parse_natural_date,
    parse_recurrence_pattern,
    calculate_next_occurrence,
    parse_reminder_offset,
    get_priority_order,
)


@dataclass
class Task:
    """
    Represents a single todo item with extended features.

    Supports Basic (title, description), Intermediate (priority, tags),
    and Advanced (due_date, recurrence, reminders, sub-tasks) features.
    """

    id: int
    title: str
    description: Optional[str] = None
    priority: Optional[str] = None  # "high", "medium", "low"
    tags: List[str] = field(default_factory=list)
    due_date: Optional[datetime] = None
    recurrence: Optional[str] = None  # "daily", "weekly:Monday", "monthly"
    reminder_time: Optional[datetime] = None
    completed: bool = False
    created_at: datetime = field(default_factory=datetime.now)
    parent_id: Optional[int] = None  # For sub-task relationships

    @property
    def is_overdue(self) -> bool:
        """Check if task is past due date and not completed."""
        if not self.due_date or self.completed:
            return False
        return datetime.now() > self.due_date

    @property
    def is_recurring(self) -> bool:
        """Check if task has recurrence pattern."""
        return self.recurrence is not None

    @property
    def has_reminder(self) -> bool:
        """Check if task has reminder set."""
        return self.reminder_time is not None

    def __str__(self) -> str:
        """Return formatted string representation of task."""
        status = "✓" if self.completed else " "
        priority_str = f" [{self.priority.upper()}]" if self.priority else ""
        tags_str = f" #{','.join(self.tags)}" if self.tags else ""
        recurrence_str = f" ({self.recurrence})" if self.recurrence else ""

        return f"[{self.id}] {status} {self.title}{priority_str}{tags_str}{recurrence_str}"

    def display_full(self) -> str:
        """Return detailed multi-line display of task."""
        lines = [
            f"ID: {self.id}",
            f"Title: {self.title}",
        ]

        if self.description:
            lines.append(f"Description: {self.description}")

        if self.priority:
            lines.append(f"Priority: {self.priority.upper()}")

        if self.tags:
            lines.append(f"Tags: {', '.join(self.tags)}")

        if self.due_date:
            lines.append(f"Due: {self.due_date.strftime('%Y-%m-%d %H:%M')}")

        if self.recurrence:
            lines.append(f"Recurrence: {self.recurrence}")

        if self.reminder_time:
            lines.append(f"Reminder: {self.reminder_time.strftime('%Y-%m-%d %H:%M')}")

        if self.parent_id:
            lines.append(f"Parent: Task {self.parent_id}")

        status = "completed" if self.completed else "pending"
        lines.append(f"Status: {status}")
        lines.append(f"Created: {self.created_at.strftime('%Y-%m-%d %H:%M')}")

        return "\n".join(lines)


class TodoManager:
    """
    Manages in-memory task storage and operations.

    Provides Basic CRUD, Intermediate (search, filter, sort),
    and Advanced (recurring, due dates, sub-tasks) functionality.
    """

    def __init__(self) -> None:
        """Initialize empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id: int = 1

    # ==================== Basic CRUD Operations ====================

    def add(
        self,
        title: str,
        description: Optional[str] = None,
        priority: Optional[str] = None,
        tags: Optional[List[str]] = None,
        due_date_str: Optional[str] = None,
        recurrence: Optional[str] = None,
        reminder_offset: Optional[str] = None,
        parent_id: Optional[int] = None,
    ) -> Task:
        """
        Create a new task with optional extended fields.

        Args:
            title: Task title (required, non-empty)
            description: Optional description
            priority: Optional priority level ("high", "medium", "low")
            tags: Optional list of tags
            due_date_str: Natural language due date
            recurrence: Recurrence pattern ("daily", "weekly:Monday", etc.)
            reminder_offset: Reminder offset ("1 hour before", etc.)
            parent_id: Parent task ID for sub-tasks

        Returns:
            Created Task object

        Raises:
            ValueError: If title is empty or priority/parent_id invalid
        """
        title = title.strip()
        if not title:
            raise ValueError("Title cannot be empty")

        # Validate priority
        if priority and priority not in ("high", "medium", "low"):
            raise ValueError("Priority must be: high, medium, or low")

        # Validate parent exists
        if parent_id and not self.get_by_id(parent_id):
            raise ValueError(f"Parent task with ID {parent_id} not found")

        # Parse due date
        due_date = None
        if due_date_str:
            due_date = parse_natural_date(due_date_str)

        # Parse and validate recurrence
        if recurrence:
            pattern = parse_recurrence_pattern(recurrence)
            if not pattern:
                raise ValueError(f"Invalid recurrence pattern: {recurrence}")

        # Calculate reminder time
        reminder_time = None
        if reminder_offset and due_date:
            reminder_time = parse_reminder_offset(reminder_offset, due_date)

        # Clean tags
        clean_tags = []
        if tags:
            clean_tags = [t.strip() for t in tags if t.strip()]

        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            priority=priority,
            tags=clean_tags,
            due_date=due_date,
            recurrence=recurrence,
            reminder_time=reminder_time,
            parent_id=parent_id,
        )

        self._tasks.append(task)
        self._next_id += 1
        return task

    def list_all(self) -> List[Task]:
        """Return copy of all tasks."""
        return list(self._tasks)

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Find task by ID or return None."""
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
        priority: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> Task:
        """
        Update task fields.

        Args:
            task_id: ID of task to update
            title: New title
            description: New description
            priority: New priority
            tags: New tags list

        Returns:
            Updated Task

        Raises:
            ValueError: If task not found
        """
        task = self.get_by_id(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")

        if title is not None:
            title = title.strip()
            if not title:
                raise ValueError("Title cannot be empty")
            task.title = title

        if description is not None:
            task.description = description

        if priority is not None:
            if priority not in ("high", "medium", "low"):
                raise ValueError("Priority must be: high, medium, or low")
            task.priority = priority

        if tags is not None:
            task.tags = [t.strip() for t in tags if t.strip()]

        return task

    def delete(self, task_id: int) -> None:
        """
        Delete task by ID.

        Args:
            task_id: ID of task to delete

        Raises:
            ValueError: If task not found
        """
        task = self.get_by_id(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")

        self._tasks.remove(task)

    def mark_complete(self, task_id: int, completed: bool = True) -> Task:
        """
        Set task completion status.

        Args:
            task_id: ID of task to update
            completed: Completion status

        Returns:
            Updated Task

        Raises:
            ValueError: If task not found
        """
        task = self.get_by_id(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")

        task.completed = completed
        return task

    # ==================== Intermediate Features ====================

    def search(self, query: str) -> List[Task]:
        """
        Search tasks by title, description, or tags.

        Args:
            query: Search query (case-insensitive partial match)

        Returns:
            List of matching tasks
        """
        query = query.lower()
        results = []

        for task in self._tasks:
            if (query in task.title.lower() or
                (task.description and query in task.description.lower()) or
                any(query in tag.lower() for tag in task.tags)):
                results.append(task)

        return results

    def filter_by_priority(self, priority: str) -> List[Task]:
        """Filter tasks by priority level."""
        return [t for t in self._tasks if t.priority == priority]

    def filter_by_tag(self, tag: str) -> List[Task]:
        """Filter tasks by tag."""
        return [t for t in self._tasks if tag in t.tags]

    def filter_by_status(self, completed: bool) -> List[Task]:
        """Filter tasks by completion status."""
        return [t for t in self._tasks if t.completed == completed]

    def filter_tasks(
        self,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> List[Task]:
        """
        Filter tasks by multiple criteria.

        Args:
            status: "pending" or "completed"
            priority: Priority level filter
            tags: List of tags (any match)

        Returns:
            Filtered list of tasks
        """
        results = list(self._tasks)

        if status == "pending":
            results = [t for t in results if not t.completed]
        elif status == "completed":
            results = [t for t in results if t.completed]

        if priority:
            results = [t for t in results if t.priority == priority]

        if tags:
            results = [t for t in results if any(tag in t.tags for tag in tags)]

        return results

    def sort_tasks(self, tasks: List[Task], by: str = "created_at", reverse: bool = False) -> List[Task]:
        """
        Sort tasks by specified field.

        Args:
            tasks: List of tasks to sort
            by: Field to sort by ("created_at", "priority", "title", "due_date")
            reverse: Sort descending if True

        Returns:
            Sorted list of tasks
        """
        def sort_key(task: Task):
            if by == "priority":
                # Higher priority first if not reverse
                order = get_priority_order(task.priority)
                return (-order if not reverse else order, task.id)
            elif by == "title":
                return task.title.lower()
            elif by == "due_date":
                # Tasks without due date go last
                return (task.due_date is None, task.due_date or datetime.min)
            else:  # created_at
                return task.created_at

        return sorted(tasks, key=sort_key, reverse=reverse)

    # ==================== Advanced Features ====================

    def get_due_soon(self, hours: int = 24) -> List[Task]:
        """Get tasks due within specified hours."""
        from datetime import timedelta
        cutoff = datetime.now() + timedelta(hours=hours)

        return [
            t for t in self._tasks
            if not t.completed and t.due_date and t.due_date <= cutoff
        ]

    def get_overdue(self) -> List[Task]:
        """Get tasks that are past due date and not completed."""
        return [t for t in self._tasks if t.is_overdue]

    def get_reminders(self) -> List[Task]:
        """Get tasks with reminders due now."""
        return [
            t for t in self._tasks
            if not t.completed and t.reminder_time and t.reminder_time <= datetime.now()
        ]

    def handle_recurring_completion(self, task: Task) -> Optional[Task]:
        """
        Create next instance of recurring task after completion.

        Args:
            task: Completed recurring task

        Returns:
            New Task instance or None if not recurring
        """
        if not task.recurrence or not task.due_date:
            return None

        pattern = parse_recurrence_pattern(task.recurrence)
        if not pattern:
            return None

        next_date = calculate_next_occurrence(task.due_date, pattern)
        if not next_date:
            return None

        # Create new instance
        new_task = Task(
            id=self._next_id,
            title=task.title,
            description=task.description,
            priority=task.priority,
            tags=list(task.tags),
            due_date=next_date,
            recurrence=task.recurrence,
            reminder_time=None,  # Will be recalculated if needed
            parent_id=task.parent_id,
        )

        self._tasks.append(new_task)
        self._next_id += 1
        return new_task

    def get_subtasks(self, parent_id: int) -> List[Task]:
        """Get all sub-tasks for a parent task."""
        return [t for t in self._tasks if t.parent_id == parent_id]

    def get_parent_chain(self, task_id: int) -> List[Task]:
        """
        Get chain of parent tasks for a task.

        Args:
            task_id: Starting task ID

        Returns:
            List of parent tasks from immediate to root
        """
        chain = []
        current = self.get_by_id(task_id)

        while current and current.parent_id:
            parent = self.get_by_id(current.parent_id)
            if parent:
                chain.append(parent)
            current = parent

        return chain
