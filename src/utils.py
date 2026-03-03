"""
Utility functions for the Console Todo App.

This module provides helper functions for:
- Multi-language message support (English/Urdu)
- Language detection
- Natural language date parsing
- User confirmation prompts
- DateTime formatting
"""

from datetime import datetime
from typing import Optional


class Messages:
    """Multi-language message support for English and Urdu."""

    ENGLISH = {
        "welcome": "Todo Console App v1.0",
        "task_added": "Task added successfully (ID: {id})",
        "task_deleted": "Task deleted successfully",
        "task_completed": "Task marked as completed",
        "task_uncompleted": "Task marked as pending",
        "task_updated": "Task updated successfully",
        "task_not_found": "Task with ID {id} not found",
        "empty_title": "Title cannot be empty",
        "unknown_command": "Unknown command '{cmd}'. Type 'help' for available commands.",
        "invalid_id": "Invalid ID format. ID must be a number.",
        "no_tasks": "No tasks found. Add a task with option 1.",
        "confirm_delete": "Delete task {id}? (y/n): ",
        "confirm_complete": "Complete recurring task {id}? (y/n): ",
        "goodbye": "Goodbye!",
        "help_title": "Available Commands",
        "menu_title": "TODO APP - Main Menu",
        "tasks_summary": "Tasks: {pending} pending | {completed} completed",
        "priority_invalid": "Priority must be: high, medium, or low",
        "tag_empty": "Tags cannot be empty",
        "parent_not_found": "Parent task with ID {id} not found",
        "parent_incomplete": "Warning: Parent task is incomplete",
        "date_parse_error": "Could not parse date: '{date}'",
        "recurrence_invalid": "Invalid recurrence pattern: '{pattern}'",
        "no_matching_tasks": "No tasks found matching '{query}'",
        "found_tasks": "Found {count} task(s)",
        "reminder_due": "REMINDER: Task '{title}' (ID: {id}) is due soon!",
    }

    URDU = {
        "welcome": "ٹوڈو کنسول ایپ v1.0",
        "task_added": "ٹاسک کامیابی سے شامل ہوگیا (ID: {id})",
        "task_deleted": "ٹاسک کامیابی سے حذف ہوگیا",
        "task_completed": "ٹاسک مکمل کے طور پر نشان زد ہوگیا",
        "task_uncompleted": "ٹاسک زیر التواء کے طور پر نشان زد ہوگیا",
        "task_updated": "ٹاسک کامیابی سے اپ ڈیٹ ہوگیا",
        "task_not_found": "ٹاسک ID {id} نہیں ملا",
        "empty_title": "عنوان خالی نہیں ہو سکتا",
        "unknown_command": "نامعلوم کمانڈ '{cmd}'۔ مدد کے لیے 'help' ٹائپ کریں۔",
        "invalid_id": "غلط ID فارمیٹ۔ ID ایک نمبر ہونا چاہیے۔",
        "no_tasks": "کوئی ٹاسک نہیں ملا۔ آپشن 1 سے ٹاسک شامل کریں۔",
        "confirm_delete": "ٹاسک {id} حذف کریں؟ (j/n): ",
        "confirm_complete": "دہرانے والا ٹاسک {id} مکمل کریں؟ (j/n): ",
        "goodbye": "الوداع!",
        "help_title": "دستیاب کمانڈز",
        "menu_title": "ٹوڈو ایپ - مینو",
        "tasks_summary": "ٹاسک: {pending} زیر التواء | {completed} مکمل",
        "priority_invalid": "ترجیح ہونی چاہیے: high, medium, یا low",
        "tag_empty": "ٹیگز خالی نہیں ہو سکتے",
        "parent_not_found": "پیرنٹ ٹاسک ID {id} نہیں ملا",
        "parent_incomplete": "انتباہ: پیرنٹ ٹاسک مکمل نہیں ہے",
        "date_parse_error": " تاریخ پر نہیں کیا جا سکتا: '{date}'",
        "recurrence_invalid": "غلط دہرانے کا پیٹرن: '{pattern}'",
        "no_matching_tasks": "'{query}' سے مطابقت رکھنے والے کوئی ٹاسک نہیں ملا",
        "found_tasks": "{count} ٹاسک(s) ملے",
        "reminder_due": "یاد دلانہ: ٹاسک '{title}' (ID: {id}) جلد ہی دیت ہو رہا ہے!",
    }

    @classmethod
    def get(cls, key: str, language: str = "en", **kwargs) -> str:
        """
        Get localized message with optional formatting.

        Args:
            key: Message key to look up
            language: Language code ("en" or "ur")
            **kwargs: Format arguments for the message

        Returns:
            Formatted message in the specified language
        """
        messages = cls.URDU if language == "ur" else cls.ENGLISH
        template = messages.get(key, key)
        try:
            return template.format(**kwargs)
        except KeyError:
            return template


def detect_language(text: str) -> str:
    """
    Detect the language of input text (English or Urdu).

    Uses Unicode range detection for Urdu characters (U+0600 to U+06FF).

    Args:
        text: Input text to analyze

    Returns:
        "ur" if Urdu characters detected, "en" otherwise
    """
    if not text:
        return "en"

    # Urdu Unicode range: U+0600 to U+06FF
    for char in text:
        if '\u0600' <= char <= '\u06FF':
            return "ur"
    return "en"


def parse_natural_date(date_str: str) -> Optional[datetime]:
    """
    Parse natural language date string to datetime.

    Uses dateparser library for natural language processing.

    Args:
        date_str: Natural language date string (e.g., "tomorrow", "next Monday 5 PM")

    Returns:
        Parsed datetime or None if parsing fails
    """
    try:
        import dateparser
        result = dateparser.parse(
            date_str,
            languages=['en'],
            settings={
                'PREFER_DATES_FROM': 'future',
                'RELATIVE_BASE': datetime.now(),
            }
        )
        return result
    except (ImportError, Exception):
        return None


def confirm_action(prompt: str) -> bool:
    """
    Ask user for confirmation (yes/no).

    Args:
        prompt: Confirmation prompt to display

    Returns:
        True if user confirms, False otherwise
    """
    response = input(prompt).strip().lower()
    return response in ['y', 'yes', 'j', 'ji', 'haan']


def format_datetime(dt: Optional[datetime]) -> str:
    """
    Format datetime for human-readable display.

    Args:
        dt: DateTime to format

    Returns:
        Formatted string or empty string if dt is None
    """
    if dt is None:
        return "-"
    return dt.strftime("%Y-%m-%d %H:%M")


def parse_reminder_offset(offset_str: str, due_date: Optional[datetime]) -> Optional[datetime]:
    """
    Parse reminder offset and calculate reminder time.

    Args:
        offset_str: Offset string (e.g., "1 hour before", "15 min before")
        due_date: Due date to calculate offset from

    Returns:
        Reminder datetime or None if parsing fails
    """
    if due_date is None:
        return None

    offset_str = offset_str.lower().strip()

    # Simple parsing for common patterns
    try:
        # Extract number and unit
        import re
        match = re.match(r'(\d+)\s*(min|minute|hour|day)s?\s*(before)?', offset_str)
        if match:
            value = int(match.group(1))
            unit = match.group(2)

            from datetime import timedelta
            if unit.startswith('min'):
                delta = timedelta(minutes=value)
            elif unit.startswith('hour'):
                delta = timedelta(hours=value)
            elif unit.startswith('day'):
                delta = timedelta(days=value)
            else:
                return None

            return due_date - delta
    except Exception:
        pass

    return None


def parse_recurrence_pattern(pattern: str) -> Optional[dict]:
    """
    Parse recurrence pattern string into structured data.

    Args:
        pattern: Recurrence pattern (e.g., "daily", "weekly:Monday")

    Returns:
        Dict with 'frequency' and optional 'day' or None if invalid
    """
    if not pattern:
        return None

    pattern = pattern.lower().strip()

    # Simple patterns
    if pattern == 'daily':
        return {'frequency': 'daily'}
    elif pattern == 'weekly':
        return {'frequency': 'weekly', 'day': None}
    elif pattern == 'monthly':
        return {'frequency': 'monthly'}
    elif pattern.startswith('weekly:'):
        day = pattern.split(':')[1].strip().capitalize()
        return {'frequency': 'weekly', 'day': day}

    return None


def calculate_next_occurrence(due_date: datetime, pattern: dict) -> Optional[datetime]:
    """
    Calculate next occurrence date for recurring task.

    Args:
        due_date: Current due date
        pattern: Recurrence pattern dict from parse_recurrence_pattern

    Returns:
        Next occurrence datetime or None
    """
    if not pattern or not due_date:
        return None

    frequency = pattern.get('frequency')
    from datetime import timedelta

    if frequency == 'daily':
        return due_date + timedelta(days=1)
    elif frequency == 'weekly':
        return due_date + timedelta(weeks=1)
    elif frequency == 'monthly':
        # Approximate monthly as 30 days
        return due_date + timedelta(days=30)

    return None


def get_priority_order(priority: Optional[str]) -> int:
    """
    Get numeric order for priority (higher = more important).

    Args:
        priority: Priority string ("high", "medium", "low", or None)

    Returns:
        Integer order (3=high, 2=medium, 1=low, 0=None)
    """
    mapping = {
        'high': 3,
        'medium': 2,
        'low': 1,
    }
    return mapping.get(priority, 0)
