from datetime import datetime
from .validation import validate_task_title, validate_task_description, validate_due_date

# Define task dictionary structure
# task = {
#     "title": "Groceries",
#     "description": "Shop at Market Basket for food",
#     "due_date": "2024-06-26",
#     "completed": True
# }

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    """
    Add a new task to the tasks list after validating inputs.
    Returns True if task was added successfully, False otherwise.
    Uses validation functions to ensure data integrity before adding tasks.
    """
    # Validate task title
    is_valid_title, title_error = validate_task_title(title)
    if not is_valid_title:
        print(f"\n[ERROR] Title: {title_error}")
        return False
    
    # Validate task description
    is_valid_description, description_error = validate_task_description(description)
    if not is_valid_description:
        print(f"\n[ERROR] Description: {description_error}")
        return False
    
    # Validate due date
    is_valid_date, date_error = validate_due_date(due_date)
    if not is_valid_date:
        print(f"\n[ERROR] Due Date: {date_error}")
        return False
    
    # All validations passed - create task dictionary
    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False
    }
    
    # Add task to tasks list
    tasks.append(task)
    print("Task added successfully!")
    return True
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    """
    Mark a task as complete by its index.
    Returns True if task was marked as complete, False otherwise.
    """
    # Validate index
    if not isinstance(index, int) or index < 0 or index >= len(tasks):
        print(f"Error: Invalid task index. Please enter a number between 0 and {len(tasks) - 1}.")
        return False
    
    # Check if task is already completed
    if tasks[index]["completed"]:
        print("Task is already marked as complete.")
        return False
    
    # Mark task as complete
    tasks[index]["completed"] = True
    print("Task marked as complete!")
    return True
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    """
    Display all pending (incomplete) tasks.
    """
    # Check if tasks list is empty
    if not tasks:
        print("No tasks currently.")
        return
    
    pending_tasks = [(i, task) for i, task in enumerate(tasks) if not task["completed"]]
    
    if not pending_tasks:
        print("No pending tasks.")
        return
    
    print("\nPending Tasks:")
    print("-" * 60)
    for index, task in pending_tasks:
        print(f"Index: {index}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Due Date: {task['due_date']}")
        print("-" * 60)

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    """
    Calculate and return the progress percentage of completed tasks.
    Returns a float representing the percentage (0-100).
    """
    if not tasks:
        return 0.0
    
    completed_count = sum(1 for task in tasks if task["completed"])
    progress = (completed_count / len(tasks)) * 100
    return progress

