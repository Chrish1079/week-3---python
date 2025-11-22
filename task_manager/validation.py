from datetime import datetime

def validate_task_title(title):
    """
    Validate task title.
    Returns a tuple (is_valid: bool, error_message: str or None).
    Returns (True, None) if valid, (False, error_message) if invalid.
    """
    # Check if title is provided
    if title is None:
        return (False, "Task title is required and cannot be None.")
    
    # Check if title is a string
    if not isinstance(title, str):
        return (False, f"Task title must be a string. Received type: {type(title).__name__}.")
    
    # Check if title is not empty after stripping whitespace
    stripped_title = title.strip()
    if len(stripped_title) == 0:
        return (False, "Task title cannot be empty. Please enter a title for your task.")
    
    # Check maximum length (optional but good practice)
    if len(stripped_title) > 200:
        return (False, "Task title is too long. Maximum length is 200 characters.")
    
    return (True, None)
    
def validate_task_description(description):
    """
    Validate task description.
    Returns a tuple (is_valid: bool, error_message: str or None).
    Returns (True, None) if valid, (False, error_message) if invalid.
    """
    # Check if description is provided
    if description is None:
        return (False, "Task description is required and cannot be None.")
    
    # Check if description is a string
    if not isinstance(description, str):
        return (False, f"Task description must be a string. Received type: {type(description).__name__}.")
    
    # Check if description is not empty after stripping whitespace
    stripped_description = description.strip()
    if len(stripped_description) == 0:
        return (False, "Task description cannot be empty. Please provide a description for your task.")
    
    # Check maximum length (optional but good practice)
    if len(stripped_description) > 1000:
        return (False, "Task description is too long. Maximum length is 1000 characters.")
    
    return (True, None)
    
def validate_due_date(due_date):
    """
    Validate due date format (YYYY-MM-DD).
    Returns a tuple (is_valid: bool, error_message: str or None).
    Returns (True, None) if valid, (False, error_message) if invalid.
    """
    # Check if due_date is provided
    if due_date is None:
        return (False, "Due date is required and cannot be None.")
    
    # Check if due_date is a string
    if not isinstance(due_date, str):
        return (False, f"Due date must be a string. Received type: {type(due_date).__name__}.")
    
    # Check if due_date is not empty after stripping whitespace
    stripped_date = due_date.strip()
    if len(stripped_date) == 0:
        return (False, "Due date cannot be empty. Please enter a due date in YYYY-MM-DD format (e.g., 2024-12-25).")
    
    # Check if the date string matches the expected format length
    if len(stripped_date) != 10:
        return (False, f"Invalid date format. Expected YYYY-MM-DD format (10 characters), received {len(stripped_date)} characters.")
    
    # Check if the date string contains the expected separators
    if stripped_date.count('-') != 2:
        return (False, "Invalid date format. Expected YYYY-MM-DD format with two hyphens.")
    
    try:
        # Try to parse the date in YYYY-MM-DD format
        parsed_date = datetime.strptime(stripped_date, "%Y-%m-%d")
        
        # Optional: Check if date is not in the past (you can remove this if past dates are allowed)
        # current_date = datetime.now().date()
        # if parsed_date.date() < current_date:
        #     return (False, "Due date cannot be in the past.")
        
        return (True, None)
    except ValueError as e:
        # Provide more specific error message based on the ValueError
        error_str = str(e).lower()
        if "unconverted data remains" in error_str:
            return (False, f"Invalid date format. '{stripped_date}' contains extra characters. Please use YYYY-MM-DD format (e.g., 2024-12-25).")
        elif "day is out of range" in error_str:
            return (False, f"Invalid date. The day '{stripped_date.split('-')[2]}' is not valid for the month. Please check the date.")
        elif "month must be in 1..12" in error_str or "month" in error_str and "range" in error_str:
            return (False, f"Invalid date. The month must be between 01 and 12. '{stripped_date}' has an invalid month.")
        else:
            return (False, f"Invalid date. '{stripped_date}' is not a valid date. Please use YYYY-MM-DD format (e.g., 2024-12-25).")

