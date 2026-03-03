"""
Full-Featured Console Todo Application - Menu-Based Interface

A comprehensive menu-driven todo application with:
- Basic CRUD operations
- Intermediate: priorities, tags, search, filter, sort
- Advanced: recurring tasks, due dates, reminders, multi-language (Urdu)

Uses only: typing, datetime, and dateparser (external dep)
"""

import shlex
import sys
from datetime import datetime

from todo import TodoManager
from utils import (
    Messages,
    detect_language,
    parse_natural_date,
    parse_reminder_offset,
    confirm_action,
    format_datetime,
)


def display_task(task, language: str = "en") -> None:
    """Display a single task with full details."""
    status_icon = "✓" if task.completed else "○"
    priority_badge = ""
    if task.priority:
        badges = {"high": "🔴", "medium": "🟡", "low": "🟢"}
        priority_badge = badges.get(task.priority, "")
        priority_str = f" [{task.priority.upper()}]"
    else:
        priority_badge = ""
        priority_str = ""

    tags_str = f" #{','.join(task.tags)}" if task.tags else ""
    recurrence_str = f" 🔁 {task.recurrence}" if task.recurrence else ""

    # Due date display
    due_str = ""
    if task.due_date:
        if task.is_overdue:
            due_str = f" ⚠️ OVERDUE: {format_datetime(task.due_date)}"
        else:
            due_str = f" 📅 {format_datetime(task.due_date)}"

    print(f"  [{task.id}] {status_icon} {task.title}{priority_str}{tags_str}{recurrence_str}{due_str}")

    if task.description:
        print(f"      └─ {task.description}")

    # Show sub-task indentation
    if task.parent_id:
        print(f"      └─ (child of task {task.parent_id})")

    # Show reminders
    if task.reminder_time and not task.completed:
        if task.reminder_time <= datetime.now():
            print(f"      ⏰ REMINDER DUE NOW!")
        else:
            print(f"      ⏰ Reminder: {format_datetime(task.reminder_time)}")

    print()


def show_menu(manager: TodoManager, language: str = "en") -> None:
    """Display main menu with current tasks summary."""
    print("\n" + "="*55)
    print(Messages.get("menu_title", language))
    print("="*55)

    # Show pending tasks count
    tasks = manager.list_all()
    pending = sum(1 for t in tasks if not t.completed)
    completed = sum(1 for t in tasks if t.completed)

    print(f"\n  {Messages.get('tasks_summary', language, pending=pending, completed=completed)}")

    # Show reminders
    reminders = manager.get_reminders()
    if reminders:
        print(f"\n  ⏰ {len(reminders)} reminder(s) due!")

    print("\n  OPTIONS:")
    print("  ┌───────────────────────────────────────────────────┐")
    print("  │  1. Add new task                                  │")
    print("  │  2. List all tasks                                │")
    print("  │  3. Search tasks                                  │")
    print("  │  4. Filter tasks                                  │")
    print("  │  5. Sort tasks                                    │")
    print("  │  6. Mark task complete                            │")
    print("  │  7. Delete task                                   │")
    print("  │  8. Update task                                   │")
    print("  │                                                   │")
    print("  │  Other: uncomplete, urdu, help                     │")
    print("  │  0. Exit                                          │")
    print("  └───────────────────────────────────────────────────┘")
    print()


def show_task_list(manager: TodoManager, tasks=None, language: str = "en") -> bool:
    """Display task list and return True if any tasks exist."""
    if tasks is None:
        tasks = manager.list_all()

    if not tasks:
        print(f"\n  {Messages.get('no_tasks', language)}")
        return False

    print("\n" + "-"*55)
    print(f"  {Messages.get('help_title', language)}:")
    print("-"*55)

    for task in tasks:
        display_task(task, language)

    # Summary
    pending = sum(1 for t in tasks if not t.completed)
    completed = sum(1 for t in tasks if t.completed)
    print(f"  Total: {len(tasks)} | Pending: {pending} | Completed: {completed}")

    return True


def get_input(prompt: str) -> str:
    """Get user input with consistent prompt."""
    try:
        return input(prompt).strip()
    except (KeyboardInterrupt, EOFError):
        print("\n")
        return "exit"


def parse_add_args(args: list, manager: TodoManager) -> dict:
    """Parse add command arguments and return kwargs."""
    kwargs = {}

    i = 0
    while i < len(args):
        arg = args[i].lower()

        if arg == "priority" and i + 1 < len(args):
            kwargs['priority'] = args[i + 1]
            i += 2
        elif arg == "tag" and i + 1 < len(args):
            if 'tags' not in kwargs:
                kwargs['tags'] = []
            kwargs['tags'].extend(args[i + 1].split(','))
            i += 2
        elif arg == "due" and i + 1 < len(args):
            kwargs['due_date_str'] = args[i + 1]
            i += 2
        elif arg == "recurrence" and i + 1 < len(args):
            kwargs['recurrence'] = args[i + 1]
            i += 2
        elif arg == "remind" and i + 1 < len(args):
            kwargs['reminder_offset'] = args[i + 1]
            i += 2
        elif arg == "parent" and i + 1 < len(args):
            kwargs['parent_id'] = int(args[i + 1])
            i += 2
        else:
            # Not a recognized flag, skip
            i += 1

    return kwargs


def handle_add_command(manager: TodoManager, args: list, language: str = "en") -> None:
    """Handle add command with arguments."""
    if not args:
        # Interactive mode
        print("\n" + "-"*55)
        print("  ADD NEW TASK")
        print("-"*50)

        title = get_input("  Task title: ")
        if not title:
            print(f"  ❌ {Messages.get('empty_title', language)}")
            return

        description = get_input("  Description (optional, press Enter to skip): ")
        if not description:
            description = None

        priority = get_input("  Priority (high/medium/low, press Enter to skip): ").lower()
        if priority not in ("high", "medium", "low"):
            priority = None

        tags_input = get_input("  Tags (comma-separated, press Enter to skip): ")
        tags = [t.strip() for t in tags_input.split(',')] if tags_input else None

        due_date = get_input("  Due date (natural language, e.g., 'tomorrow 5 PM', press Enter to skip): ")
        if not due_date:
            due_date = None

        recurrence = get_input("  Recurrence (daily/weekly:Monday/monthly, press Enter to skip): ")
        if not recurrence:
            recurrence = None

        remind_offset = get_input("  Reminder (e.g., '1 hour before', press Enter to skip): ")
        if not remind_offset:
            remind_offset = None

        parent_id = get_input("  Parent task ID (press Enter to skip): ")
        if parent_id and parent_id.isdigit():
            parent_id = int(parent_id)
        else:
            parent_id = None

        try:
            task = manager.add(
                title=title,
                description=description,
                priority=priority,
                tags=tags,
                due_date_str=due_date,
                recurrence=recurrence,
                reminder_offset=remind_offset,
                parent_id=parent_id,
            )
            print(f"\n  ✓ {Messages.get('task_added', language, id=task.id)}")

            # Show created task
            print("\n  Created task:")
            display_task(task, language)

        except ValueError as e:
            print(f"  ❌ {e}")

    else:
        # Command-line mode: add "title" [options]
        title = args[0]
        other_args = args[1:] if len(args) > 1 else []
        kwargs = parse_add_args(other_args, manager)

        try:
            task = manager.add(title=title, **kwargs)
            print(f"\n  ✓ {Messages.get('task_added', language, id=task.id)}")
            display_task(task, language)
        except ValueError as e:
            print(f"  ❌ {e}")


def handle_search_command(manager: TodoManager, args: list, language: str = "en") -> None:
    """Handle search command."""
    if not args:
        print("  Usage: search <keyword>")
        return

    query = ' '.join(args)
    results = manager.search(query)

    if results:
        print(f"\n  {Messages.get('found_tasks', language, count=len(results))}: '{query}'")
        show_task_list(manager, tasks=results, language=language)
    else:
        print(f"\n  {Messages.get('no_matching_tasks', language, query=query)}")


def handle_filter_command(manager: TodoManager, args: list, language: str = "en") -> None:
    """Handle filter command."""
    kwargs = {}

    i = 0
    while i < len(args):
        arg = args[i].lower()
        if arg == "priority" and i + 1 < len(args):
            kwargs['priority'] = args[i + 1]
            i += 2
        elif arg == "tag" and i + 1 < len(args):
            if 'tags' not in kwargs:
                kwargs['tags'] = []
            kwargs['tags'].append(args[i + 1])
            i += 2
        elif arg == "status" and i + 1 < len(args):
            kwargs['status'] = args[i + 1]
            i += 2
        else:
            i += 1

    results = manager.filter_tasks(**kwargs)

    if results:
        print(f"\n  Filtered results ({len(results)} task(s)):")
        show_task_list(manager, tasks=results, language=language)
    else:
        print(f"\n  No tasks match the filter criteria.")


def handle_sort_command(manager: TodoManager, args: list, language: str = "en") -> None:
    """Handle sort command."""
    sort_by = "created_at"
    reverse = False

    if args:
        sort_by = args[0].lower()
        if len(args) > 1 and args[1].lower() in ("desc", "reverse"):
            reverse = True

    tasks = manager.list_all()
    sorted_tasks = manager.sort_tasks(tasks, by=sort_by, reverse=reverse)

    print(f"\n  Tasks sorted by {sort_by}" + (" (descending)" if reverse else " (ascending)") + ":")
    show_task_list(manager, tasks=sorted_tasks, language=language)


def handle_update_command(manager: TodoManager, args: list, language: str = "en") -> None:
    """Handle update command."""
    if not args or not args[0].isdigit():
        print("  Usage: update <id> [\"new title\"] [new description]")
        return

    task_id = int(args[0])
    task = manager.get_by_id(task_id)

    if not task:
        print(f"  ❌ {Messages.get('task_not_found', language, id=task_id)}")
        return

    # If only ID provided, go interactive
    if len(args) == 1:
        print(f"\n  Current title: {task.title}")
        new_title = get_input("  New title (press Enter to keep): ")

        print(f"  Current description: {task.description or '(none)'}")
        new_desc = get_input("  New description (press Enter to keep): ")

        try:
            manager.update(
                task_id,
                title=new_title if new_title else None,
                description=new_desc if new_desc else None
            )
            print(f"\n  ✓ {Messages.get('task_updated', language)}")
        except ValueError as e:
            print(f"  ❌ {e}")
    else:
        # Parse from command line
        new_title = args[1]
        new_desc = ' '.join(args[2:]) if len(args) > 2 else None

        try:
            manager.update(task_id, title=new_title, description=new_desc)
            print(f"\n  ✓ {Messages.get('task_updated', language)}")
        except ValueError as e:
            print(f"  ❌ {e}")


def handle_urdu_command(manager: TodoManager, text: str) -> None:
    """Handle Urdu language command."""
    language = "ur"

    # Simple Urdu command mapping
    if any(word in text for word in ["شامل", "بناؤ", "add"]):
        # Extract task title (everything after first word)
        parts = text.split(None, 1)
        title = parts[1] if len(parts) > 1 else ""
        if title:
            try:
                task = manager.add(title=title)
                print(f"\n  {Messages.get('task_added', language, id=task.id)}")
            except ValueError as e:
                print(f"  ❌ {e}")
    elif any(word in text for word in ["دکھاؤ", "فہرست", "list", "show"]):
        show_task_list(manager, language=language)
    elif any(word in text for word in ["حذف", "delete"]):
        # Extract ID
        parts = text.split()
        for part in parts:
            if part.isdigit():
                try:
                    if confirm_action(Messages.get('confirm_delete', language, id=part)):
                        manager.delete(int(part))
                        print(f"\n  {Messages.get('task_deleted', language)}")
                except ValueError as e:
                    print(f"  ❌ {e}")
                break
    else:
        print(f"\n  {Messages.get('unknown_command', language, cmd=text)}")


def show_help(language: str = "en") -> None:
    """Display help information."""
    print("\n" + "-"*55)
    print(f"  {Messages.get('help_title', language)}:")
    print("-"*55)

    if language == "en":
        print("  MENU OPTIONS:")
        print("    1 or add     - Add a new task")
        print("    2 or list    - Show all tasks")
        print("    3 or search  - Search tasks")
        print("    4 or filter  - Filter tasks")
        print("    5 or sort    - Sort tasks")
        print("    6 or complete - Mark task complete")
        print("    7 or delete  - Delete a task")
        print("    8 or update  - Update a task")
        print("    0 or exit    - Quit the app")
        print()
        print("  OTHER COMMANDS:")
        print("    uncomplete <id>   - Mark task pending")
        print("    urdu <command>    - Use Urdu language")
        print("    help              - Show this help")
        print()
        print("  INTERMEDIATE:")
        print("    filter priority <high/medium/low>")
        print("    filter tag <name>")
        print("    filter status <pending/completed>")
        print("    sort <field> [desc]")
        print()
        print("  ADD EXAMPLES:")
        print('    add "Meeting" priority high tag work')
        print('    add "Standup" due "tomorrow 9 AM" recurrence daily')
        print('    add "Report" due "next Monday" remind "2 hours before"')
        print("  ADD EXAMPLES:")
        print('    add "Meeting" priority high tag work')
        print('    add "Standup" due "tomorrow 9 AM" recurrence daily')
        print('    add "Report" due "next Monday" remind "2 hours before"')
    else:
        print("  بنیادی کمانڈز:")
        print("    1 یا add     - نیا ٹاسک شامل کریں")
        print("    2 یا list    - تمام ٹاسک دکھائیں")
        print("    8 یا update  - ٹاسک اپ ڈیٹ کریں")
        print("    0 یا exit    - ایپ سے باہر نکلیں")
        print()
        print("  اردو میں کمانڈ استعمال کریں:")
        print('    urdu "نیا ٹاسک شامل کرو"')


def check_and_show_reminders(manager: TodoManager, language: str = "en") -> None:
    """Check and display reminders."""
    reminders = manager.get_reminders()
    for task in reminders:
        print(f"\n  ⏰ {Messages.get('reminder_due', language, title=task.title, id=task.id)}")


def main() -> None:
    """Main application loop with menu interface."""
    manager = TodoManager()
    current_language = "en"

    print("\n" + "="*55)
    print(f"       {Messages.get('welcome', current_language)}")
    print("="*55)

    while True:
        # Check for reminders before showing menu
        check_and_show_reminders(manager, current_language)

        show_menu(manager, current_language)

        choice = get_input("  Your choice (0-7 or command name): ").strip()

        # Detect language if input contains Urdu
        detected = detect_language(choice)
        if detected == "ur" and current_language == "en":
            current_language = "ur"

        # Handle exit
        if choice.lower() in ("0", "exit", "quit", "q", "خروج"):
            print(f"\n  {Messages.get('goodbye', current_language)}\n")
            break

        # ADD task (option 1)
        elif choice.lower() in ("1", "add"):
            handle_add_command(manager, [], current_language)
            get_input("\n  Press Enter to continue...")

        # LIST all tasks (option 2)
        elif choice.lower() in ("2", "list"):
            show_task_list(manager, language=current_language)
            get_input("\n  Press Enter to continue...")

        # SEARCH tasks (option 3)
        elif choice.lower().startswith("search"):
            parts = choice.split(None, 1)
            args = parts[1].split() if len(parts) > 1 else []
            handle_search_command(manager, args, current_language)
            get_input("\n  Press Enter to continue...")

        # FILTER tasks (option 4)
        elif choice.lower().startswith("filter"):
            parts = choice.split()
            args = parts[1:] if len(parts) > 1 else []
            handle_filter_command(manager, args, current_language)
            get_input("\n  Press Enter to continue...")

        # SORT tasks (option 5)
        elif choice.lower().startswith("sort"):
            parts = choice.split()
            args = parts[1:] if len(parts) > 1 else []
            handle_sort_command(manager, args, current_language)
            get_input("\n  Press Enter to continue...")

        # MARK COMPLETE (option 6)
        elif choice.lower() in ("6", "complete", "done"):
            show_task_list(manager, language=current_language)
            task_id = get_input("\n  Enter task ID to mark complete: ")
            if task_id.isdigit():
                try:
                    task = manager.get_by_id(int(task_id))
                    if task and task.is_recurring:
                        if confirm_action(Messages.get('confirm_complete', current_language, id=task_id)):
                            manager.mark_complete(int(task_id))
                            new_task = manager.handle_recurring_completion(task)
                            print(f"\n  ✓ {Messages.get('task_completed', current_language)}")
                            if new_task:
                                print(f"  ✓ New instance created (ID: {new_task.id})")
                    else:
                        manager.mark_complete(int(task_id))
                        print(f"\n  ✓ {Messages.get('task_completed', current_language)}")
                except ValueError as e:
                    print(f"  ❌ {e}")
            else:
                print(f"  ❌ {Messages.get('invalid_id', current_language)}")
            get_input("\n  Press Enter to continue...")

        # DELETE task (option 7)
        elif choice.lower() in ("7", "delete", "del"):
            show_task_list(manager, language=current_language)
            task_id = get_input("\n  Enter task ID to delete: ")
            if task_id.isdigit():
                try:
                    if confirm_action(Messages.get('confirm_delete', current_language, id=task_id)):
                        manager.delete(int(task_id))
                        print(f"\n  ✓ {Messages.get('task_deleted', current_language)}")
                    else:
                        print("  Cancelled.")
                except ValueError as e:
                    print(f"  ❌ {e}")
            else:
                print(f"  ❌ {Messages.get('invalid_id', current_language)}")
            get_input("\n  Press Enter to continue...")

        # UPDATE task (option 8)
        elif choice.lower() in ("8", "update") or choice.lower().startswith("update"):
            parts = choice.split()
            args = parts[1:] if len(parts) > 1 else []
            handle_update_command(manager, args, current_language)
            get_input("\n  Press Enter to continue...")

        # UNCOMPLETE / MARK PENDING
        elif choice.lower().startswith("uncomplete"):
            parts = choice.split()
            if len(parts) > 1 and parts[1].isdigit():
                try:
                    manager.mark_complete(int(parts[1]), False)
                    print(f"\n  ✓ {Messages.get('task_uncompleted', current_language)}")
                except ValueError as e:
                    print(f"  ❌ {e}")
            else:
                print("  Usage: uncomplete <id>")
            get_input("\n  Press Enter to continue...")

        # URDU command
        elif choice.lower().startswith("urdu"):
            parts = choice.split(None, 1)
            if len(parts) > 1:
                handle_urdu_command(manager, parts[1])
            get_input("\n  Press Enter to continue...")

        # HELP
        elif choice.lower() in ("help", "h", "?", "مدد"):
            show_help(current_language)
            get_input("\n  Press Enter to continue...")

        else:
            print(f"\n  {Messages.get('unknown_command', current_language, cmd=choice)}")
            print("  Tip: Type 0-7, 'help', or 'h' for commands")
            get_input("\n  Press Enter to continue...")


if __name__ == "__main__":
    main()
