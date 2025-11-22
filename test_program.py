"""
Comprehensive test script for Task Management System
Tests all validation functions and user scenarios
"""

from task_manager.task_utils import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress, tasks
from task_manager.validation import validate_task_title, validate_task_description, validate_due_date

def print_test_header(test_name):
    """Print formatted test header"""
    print("\n" + "=" * 70)
    print(f"TEST: {test_name}")
    print("=" * 70)

def test_validation_functions():
    """Test all validation functions with various inputs"""
    print_test_header("VALIDATION FUNCTIONS TESTING")
    
    # Test validate_task_title
    print("\n--- Testing validate_task_title ---")
    test_cases = [
        ("Valid Title", True, "Normal valid title"),
        ("", False, "Empty string"),
        ("   ", False, "Whitespace only"),
        (None, False, "None value"),
        (123, False, "Non-string type"),
        ("A" * 201, False, "Too long (>200 chars)"),
        ("Short", True, "Short valid title"),
    ]
    
    for input_val, expected_valid, description in test_cases:
        is_valid, error = validate_task_title(input_val)
        status = "[PASS]" if is_valid == expected_valid else "[FAIL]"
        print(f"  {status} | {description}")
        if not is_valid:
            print(f"         Error: {error[:60]}...")
    
    # Test validate_task_description
    print("\n--- Testing validate_task_description ---")
    test_cases = [
        ("Valid description", True, "Normal valid description"),
        ("", False, "Empty string"),
        ("   ", False, "Whitespace only"),
        (None, False, "None value"),
        (123, False, "Non-string type"),
        ("A" * 1001, False, "Too long (>1000 chars)"),
        ("This is a valid description", True, "Valid description"),
    ]
    
    for input_val, expected_valid, description in test_cases:
        is_valid, error = validate_task_description(input_val)
        status = "[PASS]" if is_valid == expected_valid else "[FAIL]"
        print(f"  {status} | {description}")
        if not is_valid:
            print(f"         Error: {error[:60]}...")
    
    # Test validate_due_date
    print("\n--- Testing validate_due_date ---")
    test_cases = [
        ("2024-12-25", True, "Valid date format"),
        ("2024-06-26", True, "Valid date format"),
        ("", False, "Empty string"),
        ("   ", False, "Whitespace only"),
        (None, False, "None value"),
        (123, False, "Non-string type"),
        ("12-25-2024", False, "Wrong format (MM-DD-YYYY)"),
        ("2024/12/25", False, "Wrong separator"),
        ("2024-13-45", False, "Invalid date values"),
        ("2024-02-30", False, "Invalid day for month"),
        ("2024-12", False, "Incomplete date"),
        ("2024-12-25-extra", False, "Extra characters"),
        ("24-12-25", False, "Wrong year format"),
    ]
    
    for input_val, expected_valid, description in test_cases:
        is_valid, error = validate_due_date(input_val)
        status = "[PASS]" if is_valid == expected_valid else "[FAIL]"
        print(f"  {status} | {description}")
        if not is_valid:
            print(f"         Error: {error[:60]}...")

def test_add_task_scenarios():
    """Test add_task function with various scenarios"""
    print_test_header("ADD TASK FUNCTION TESTING")
    
    # Clear tasks for clean testing
    tasks.clear()
    print(f"Starting with {len(tasks)} tasks\n")
    
    # Test valid task addition
    print("1. Testing valid task addition:")
    result = add_task("Buy Groceries", "Get milk, eggs, and bread", "2024-12-25")
    print(f"   Result: {'[PASS]' if result else '[FAIL]'} | Expected: True")
    print(f"   Tasks count: {len(tasks)} (Expected: 1)\n")
    
    # Test invalid title
    print("2. Testing invalid title (empty):")
    result = add_task("", "Some description", "2024-12-25")
    print(f"   Result: {'[PASS]' if not result else '[FAIL]'} | Expected: False")
    print(f"   Tasks count: {len(tasks)} (Expected: 1, no new task added)\n")
    
    # Test invalid description
    print("3. Testing invalid description (empty):")
    result = add_task("Valid Title", "", "2024-12-25")
    print(f"   Result: {'[PASS]' if not result else '[FAIL]'} | Expected: False")
    print(f"   Tasks count: {len(tasks)} (Expected: 1, no new task added)\n")
    
    # Test invalid date format
    print("4. Testing invalid date format:")
    result = add_task("Valid Title", "Valid description", "12-25-2024")
    print(f"   Result: {'[PASS]' if not result else '[FAIL]'} | Expected: False")
    print(f"   Tasks count: {len(tasks)} (Expected: 1, no new task added)\n")
    
    # Test invalid date value
    print("5. Testing invalid date value:")
    result = add_task("Valid Title", "Valid description", "2024-13-45")
    print(f"   Result: {'[PASS]' if not result else '[FAIL]'} | Expected: False")
    print(f"   Tasks count: {len(tasks)} (Expected: 1, no new task added)\n")
    
    # Add another valid task
    print("6. Adding another valid task:")
    result = add_task("Study Python", "Complete week 3 assignment", "2024-12-30")
    print(f"   Result: {'[PASS]' if result else '[FAIL]'} | Expected: True")
    print(f"   Tasks count: {len(tasks)} (Expected: 2)\n")

def test_view_pending_tasks():
    """Test view_pending_tasks function"""
    print_test_header("VIEW PENDING TASKS TESTING")
    
    print("1. Viewing pending tasks (should show 2 tasks):")
    view_pending_tasks()
    
    print("\n2. Testing with all tasks completed:")
    # Mark all tasks as complete
    for i in range(len(tasks)):
        mark_task_as_complete(i)
    view_pending_tasks()
    
    print("\n3. Testing with empty tasks list:")
    tasks.clear()
    view_pending_tasks()

def test_mark_complete_scenarios():
    """Test mark_task_as_complete function"""
    print_test_header("MARK TASK AS COMPLETE TESTING")
    
    # Add some tasks for testing
    tasks.clear()
    add_task("Task 1", "First task", "2024-12-25")
    add_task("Task 2", "Second task", "2024-12-26")
    add_task("Task 3", "Third task", "2024-12-27")
    
    print(f"Starting with {len(tasks)} tasks\n")
    
    # Test valid completion
    print("1. Marking task 0 as complete:")
    result = mark_task_as_complete(0)
    print(f"   Result: {'[PASS]' if result else '[FAIL]'} | Expected: True\n")
    
    # Test invalid index (negative)
    print("2. Testing invalid index (negative):")
    result = mark_task_as_complete(-1)
    print(f"   Result: {'[PASS]' if not result else '[FAIL]'} | Expected: False\n")
    
    # Test invalid index (too high)
    print("3. Testing invalid index (too high):")
    result = mark_task_as_complete(100)
    print(f"   Result: {'[PASS]' if not result else '[FAIL]'} | Expected: False\n")
    
    # Test marking already completed task
    print("4. Testing marking already completed task:")
    result = mark_task_as_complete(0)
    print(f"   Result: {'[PASS]' if not result else '[FAIL]'} | Expected: False\n")

def test_progress_calculation():
    """Test calculate_progress function"""
    print_test_header("PROGRESS CALCULATION TESTING")
    
    # Clear and add tasks
    tasks.clear()
    add_task("Task 1", "Description 1", "2024-12-25")
    add_task("Task 2", "Description 2", "2024-12-26")
    add_task("Task 3", "Description 3", "2024-12-27")
    add_task("Task 4", "Description 4", "2024-12-28")
    
    print(f"Total tasks: {len(tasks)}")
    
    # Test with no completed tasks
    progress = calculate_progress()
    print(f"1. Progress with 0 completed: {progress}% (Expected: 0.0%)")
    
    # Mark 1 task complete (25%)
    mark_task_as_complete(0)
    progress = calculate_progress()
    print(f"2. Progress with 1 completed: {progress}% (Expected: 25.0%)")
    
    # Mark 2 more tasks complete (75%)
    mark_task_as_complete(1)
    mark_task_as_complete(2)
    progress = calculate_progress()
    print(f"3. Progress with 3 completed: {progress}% (Expected: 75.0%)")
    
    # Mark all complete (100%)
    mark_task_as_complete(3)
    progress = calculate_progress()
    print(f"4. Progress with all completed: {progress}% (Expected: 100.0%)")
    
    # Test with empty list
    tasks.clear()
    progress = calculate_progress()
    print(f"5. Progress with no tasks: {progress}% (Expected: 0.0%)")

def run_all_tests():
    """Run comprehensive test suite"""
    print("\n" + "=" * 70)
    print("COMPREHENSIVE TEST SUITE FOR TASK MANAGEMENT SYSTEM")
    print("=" * 70)
    
    test_validation_functions()
    test_add_task_scenarios()
    test_view_pending_tasks()
    test_mark_complete_scenarios()
    test_progress_calculation()
    
    print("\n" + "=" * 70)
    print("ALL TESTS COMPLETED")
    print("=" * 70)
    print("\nReview the results above. All tests marked with [PASS] should work correctly.")
    print("If any tests show [FAIL], review the validation logic.")

if __name__ == "__main__":
    run_all_tests()

